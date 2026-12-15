"""Only create databases under a new TemporaryDirectory. No external DSNs."""

import contextlib
import hashlib
import os
import secrets
import shutil
import socket
import subprocess as sp
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DRIVER = "mysql-connector-j-8.4.0.jar"
SHA = "d77962877d010777cff997015da90ee689f0f4bb76848340e1488f2b83332af5"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compile_lab(tmp):
    jar = Path(os.environ.get("LAB_JDBC", ROOT / ".cache" / DRIVER)).resolve()
    if not jar.exists():
        jar.parent.mkdir(exist_ok=True)
        url = (
            "https://repo.maven.apache.org/maven2/com/mysql/mysql-connector-j/8.4.0/"
            + DRIVER
        )
        sp.run(["curl", "-fsSL", "--retry", "2", url, "-o", jar], check=True)
    require(
        hashlib.sha256(jar.read_bytes()).hexdigest() == SHA, "JDBC checksum mismatch"
    )
    javac = ["javac"] if shutil.which("javac") else ["java", "com.sun.tools.javac.Main"]
    sp.run([*javac, "-d", tmp, *sorted((ROOT / "src").glob("*.java"))], check=True)
    return ["java", "-cp", os.pathsep.join(map(str, [tmp, jar]))]


def port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Database:
    def __init__(self, home):
        home.mkdir(mode=0o700)
        self.home = home
        self.socket = home / "local.sock"
        self.port = port()
        self.secret = secrets.token_hex(24)
        self.admin = secrets.token_hex(24)
        self.client = [
            "--no-defaults",
            "--protocol=SOCKET",
            f"--socket={self.socket}",
            "-uroot",
        ]
        self.env = dict(os.environ, LAB_PORT=str(self.port), LAB_PASS=self.secret)
        self.env.pop("MYSQL_PWD", None)

    def cli(self, args, data=b""):
        return sp.run(
            args,
            env=dict(self.env, MYSQL_PWD=self.admin),
            input=data,
            stdout=sp.PIPE,
            stderr=sp.PIPE,
            check=True,
            timeout=90,
        ).stdout

    def sql(self, statement):
        return (
            self.cli(["mysql", *self.client, "-BN", "lab"], statement.encode())
            .decode()
            .strip()
        )

    def dump(self, data_only=False):
        flags = (
            ["--no-create-info", "--skip-extended-insert", "--compact"]
            if data_only
            else []
        )
        return self.cli(
            [
                "mysqldump",
                *self.client,
                "--single-transaction",
                "--order-by-primary",
                "--skip-comments",
                "--skip-dump-date",
                "--set-gtid-purged=OFF",
                "--no-tablespaces",
                *flags,
                "lab",
            ]
        )

    def restore(self, data):
        self.cli(["mysql", *self.client, "lab"], data)

    @contextlib.contextmanager
    def running(self):
        h = self.home
        args = [
            shutil.which("mysqld") or "/usr/sbin/mysqld",
            "--no-defaults",
            f"--datadir={h}/data",
            f"--socket={self.socket}",
            f"--pid-file={h}/pid",
            "--mysqlx=OFF",
            "--skip-log-bin",
            "--innodb-buffer-pool-size=64M",
            "--innodb-redo-log-capacity=32M",
            "--secure-file-priv=NULL",
            "--bind-address=127.0.0.1",
            f"--port={self.port}",
        ]
        if os.environ.get("MYSQL_HOME_LAB"):
            args += ["--basedir=" + os.environ["MYSQL_HOME_LAB"]]
        init = h / "init.sql"
        init.write_text(f"""ALTER USER 'root'@'localhost' IDENTIFIED BY '{self.admin}';
CREATE DATABASE lab;
CREATE USER 'runner'@'127.0.0.1' IDENTIFIED BY '{self.secret}';
GRANT SELECT,INSERT,UPDATE ON lab.* TO 'runner'@'127.0.0.1';
""")
        with (h / "mysql.log").open("w") as log:
            sp.run(
                args + ["--initialize-insecure"],
                cwd=h,
                stderr=log,
                check=True,
                timeout=90,
            )
            proc = sp.Popen(args + [f"--init-file={init}"], cwd=h, stderr=log)
            try:
                for _ in range(300):
                    if proc.poll() is not None:
                        raise RuntimeError("Local MySQL stopped during setup")
                    try:
                        if self.sql("SELECT 1") == "1":
                            break
                    except sp.CalledProcessError:
                        time.sleep(0.1)
                else:
                    raise TimeoutError("Local MySQL not ready")
                init.unlink()
                yield self
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    proc.wait(timeout=40)

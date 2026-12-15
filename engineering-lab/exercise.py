"""Assertions use committed state from a separate database connection."""

import gzip
import hashlib
import http.client
import json
import shutil
import subprocess as sp
import time
from collections import Counter
from contextlib import contextmanager

from sandbox import ROOT, require


def seed(db, files):
    db.sql((ROOT / "src/schema.sql").read_text())
    db.sql("""
        SET SESSION cte_max_recursion_depth=51000;
        INSERT INTO product WITH RECURSIVE seq(n) AS (
            SELECT 0 UNION ALL SELECT n+1 FROM seq WHERE n<49999
        ) SELECT n,MOD(n,1000),CONCAT('sku-',LPAD(n,5,'0')) FROM seq;
        INSERT INTO orders SELECT 1000+id,500,'JPY','open' FROM product WHERE id < 1000;
        INSERT INTO orders SELECT 1+id,500,'JPY',IF(id=3,'cancelled','open')
            FROM product WHERE id<7;
    """)
    files.mkdir()
    for n in range(24):
        (files / f"label-{n}.txt").write_text(f"SYNTHETIC · sku-{n:05d}\n")


def payments(db, java, tmp):
    def run(order, receipt, repeats=1, amount=500, currency="JPY", crash=False):
        args = [
            "crash" if crash else "one",
            str(order),
            receipt,
            str(amount),
            currency,
            str(repeats),
        ]
        proc = sp.run(
            [*java, "Race", *args],
            env=db.env,
            capture_output=True,
            text=True,
            timeout=30,
        )
        require(
            proc.returncode == (91 if crash else 0), f"Worker exit {proc.returncode}"
        )
        return proc.stdout.splitlines()

    def state(i, expected):
        actual = db.sql(f"""SELECT state,
            (SELECT COUNT(*) FROM ledger WHERE order_id={i}),
            (SELECT COUNT(*) FROM outbox WHERE order_id={i}),
            (SELECT COUNT(*) FROM review WHERE order_id={i})
            FROM orders WHERE id={i}""").split()
        require(actual == expected.split(), f"Order {i}: {actual}, expected {expected}")
        return dict(
            zip(
                ("order", "ledger", "outbox", "review"),
                [actual[0], *map(int, actual[1:])],
            )
        )

    result = {}
    workers = []
    try:
        for role in ("webhook", "poll"):
            workers.append(
                sp.Popen(
                    [*java, "Race", role, "12"],
                    cwd=tmp,
                    env=db.env,
                    stdout=sp.PIPE,
                    text=True,
                )
            )
        for _ in range(400):
            if len(list(tmp.glob("*.ready"))) == 2:
                break
            require(
                all(p.poll() is None for p in workers),
                "Worker terminated before barrier",
            )
            time.sleep(0.05)
        else:
            raise TimeoutError("Race setup")
        (tmp / "start").touch()
        responses = Counter()
        for proc in workers:
            responses.update(proc.communicate(timeout=30)[0].splitlines())
            require(proc.returncode == 0, "Worker failed")
    finally:
        for proc in workers:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
    require(responses == {"POSTED": 1, "REPLAY": 23}, responses)
    result["parallel"] = dict(state(1, "paid 1 1 0"), jvms=2, responses=dict(responses))

    require(run(2, "dup", 100) == ["POSTED"] + ["REPLAY"] * 99, "Duplicate delivery")
    result["sequential_100"] = state(2, "paid 1 1 0")
    require(run(3, "wrong", amount=501) == ["MISMATCH"], "Amount")
    result["amount_mismatch"] = state(3, "open 0 0 1")
    require(run(3, "other", currency="EUR") == ["MISMATCH"], "Currency")
    result["currency_mismatch"] = state(3, "open 0 0 2")
    require(run(4, "late", 2) == ["CANCELLED"] * 2, "Cancellation")
    result["late_payment"] = state(4, "cancelled 0 0 1")
    require(
        run(5, "first") == ["POSTED"] and run(5, "second", 2) == ["SECOND_CAPTURE"] * 2,
        "Second capture",
    )
    require(
        db.sql("SELECT receipt FROM ledger WHERE order_id=5") == "first",
        "Original replaced",
    )
    result["second_capture"] = state(5, "paid 1 1 1")
    require(run(6, "first") == ["CONFLICT"], "Reused transaction")
    result["cross_order"] = state(6, "open 0 0 1")
    run(7, "crash", crash=True)
    result["before_retry"] = state(7, "open 0 0 0")
    require(run(7, "crash", 2) == ["POSTED", "REPLAY"], "Crash retry")
    result["after_retry"] = state(7, "paid 1 1 0")
    return result


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory(db, files):
    tables = ("product", "orders", "ledger", "outbox", "review")
    rows = db.sql("SELECT " + ",".join(f"(SELECT COUNT(*) FROM {t})" for t in tables))
    invalid = db.sql("""SELECT COUNT(*) FROM orders o LEFT JOIN ledger l ON o.id=l.order_id
        LEFT JOIN outbox e ON o.id=e.order_id WHERE (o.state='paid') != (l.order_id IS NOT NULL)
        OR (o.state='paid') != (e.order_id IS NOT NULL) OR l.amount<>o.due""")
    require(invalid == "0", "Broken payment invariant")
    return {
        "rows": dict(zip(tables, map(int, rows.split()))),
        "data_sha256": sha(db.dump(True)),
        "files": {p.name: sha(p.read_bytes()) for p in sorted(files.iterdir())},
    }


def snapshot(db, files, target):
    target.mkdir()
    info = inventory(db, files)
    start = time.perf_counter()
    data = gzip.compress(db.dump(), mtime=0)
    (target / "data.sql.gz").write_bytes(data)
    shutil.copytree(files, target / "files")
    manifest = {"backup_sha256": sha(data), "inventory": info}
    (target / "manifest.json").write_text(json.dumps(manifest))
    return round((time.perf_counter() - start) * 1000, 1)


def checked_data(backup):
    m = json.loads((backup / "manifest.json").read_text())
    data = (backup / "data.sql.gz").read_bytes()
    require(sha(data) == m["backup_sha256"], "Damaged SQL snapshot")
    for name, digest in m["inventory"]["files"].items():
        require(
            sha((backup / "files" / name).read_bytes()) == digest, "Damaged attachment"
        )
    return gzip.decompress(data), m["inventory"]


def corrupt_copy_test(backup, tmp):
    clone = tmp / "damaged"
    shutil.copytree(backup, clone)
    (clone / "files/label-0.txt").write_text("fault")
    try:
        checked_data(clone)
    except AssertionError as e:
        require(str(e) == "Damaged attachment", "Wrong error")
        return True
    raise AssertionError("Damage went undetected")


@contextmanager
def service(java, db):
    proc = sp.Popen(
        [*java, "-Dsun.net.httpserver.nodelay=true", "Reads"],
        env=db.env,
        stdout=sp.PIPE,
        text=True,
    )
    try:
        yield int(proc.stdout.readline())
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def restore(db, java, backup, files):
    require(not db.sql("SHOW TABLES"), "Target must be empty")
    start = time.perf_counter()
    data, expected = checked_data(backup)
    db.restore(data)
    shutil.copytree(backup / "files", files)
    imported = time.perf_counter()
    observed = inventory(db, files)
    require(observed == expected, "Restored content differs")
    with service(java, db) as port:
        client = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
        try:
            client.request("GET", "/orders?7")
            response = client.getresponse()
            require(
                response.status == 200 and json.loads(response.read()) == [1007],
                "Read after restore",
            )
            ready = time.perf_counter()
        finally:
            client.close()
    return {
        "import_ms": round((imported - start) * 1000, 1),
        "verified_read_ms": round((ready - start) * 1000, 1),
        "data_sha256": observed["data_sha256"],
        "rows": observed["rows"],
        "files_checked": len(observed["files"]),
        "invariant_errors": 0,
    }

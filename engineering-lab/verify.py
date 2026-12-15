#!/usr/bin/env python3
"""One command. Dedicated loopback instances only. Python 3.10+, Linux."""

import csv
import gzip
import json
import os
import platform
import subprocess as sp
import time
from pathlib import Path
from tempfile import TemporaryDirectory

from benchmark import run_reads
from exercise import corrupt_copy_test, payments, restore, seed, sha, snapshot
from sandbox import ROOT, Database, compile_lab, require


def source_digest():
    files = [*ROOT.glob("*.py"), *(ROOT / "src").glob("*")]
    return sha(
        b"".join(
            str(f.relative_to(ROOT)).encode() + b"\0" + f.read_bytes() + b"\0"
            for f in sorted(files)
        )
    )


def main():
    require(os.getuid() != 0, "Run as a normal user with MySQL binaries on PATH")
    result = {
        "source_sha256": source_digest(),
        "runtime": {
            "python": platform.python_version(),
            "arch": platform.machine(),
            "os": platform.system(),
            "java": sp.check_output(
                ["java", "-version"], stderr=sp.STDOUT, text=True
            ).splitlines()[0],
            "cpu_max": Path("/sys/fs/cgroup/cpu.max").read_text().strip()
            if Path("/sys/fs/cgroup/cpu.max").exists()
            else None,
        },
    }
    rows = []
    with TemporaryDirectory(prefix="shoplab-", dir="/tmp") as wd:
        work = Path(wd)
        java = compile_lab(work)
        backup = work / "snapshot"
        with Database(work / "primary").running() as db:
            result["runtime"]["mysql"] = db.sql("SELECT VERSION()")
            seed(db, work / "images")
            result["payments"] = payments(db, java, work)
            print("Payment assertions passed", flush=True)
            result["http"] = run_reads(db, java, rows)
            snap = snapshot(db, work / "images", backup)
        damaged = corrupt_copy_test(backup, work)
        cold = time.perf_counter()
        with Database(work / "clean").running() as db:
            dr = restore(db, java, backup, work / "new-files")
            # End-to-end timer includes initialization and the read service shutdown.
            dr.update(
                backup_ms=snap,
                corrupt_copy_rejected=damaged,
                cold_drill_ms=round((time.perf_counter() - cold) * 1000, 1),
            )
            result["recovery"] = dr
            print("Drill passed", dr, flush=True)
    require(result["source_sha256"] == source_digest(), "Source changed while running")
    dest = ROOT / "latest"
    dest.mkdir(exist_ok=True)
    with gzip.open(
        dest / "requests.csv.gz", "wt", encoding="utf-8", newline=""
    ) as stream:
        writer = csv.writer(stream)
        writer.writerow(["phase", "client", "sequence", "valid", "latency_us"])
        writer.writerows(rows)
    result["samples_sha256"] = sha((dest / "requests.csv.gz").read_bytes())
    (dest / "run.json").write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print("PASS: latest/run.json and latest/requests.csv.gz")


if __name__ == "__main__":
    main()

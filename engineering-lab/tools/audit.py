"""Offline evidence check. Recalculate tail percentiles from every recorded response."""

import csv
import gzip
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify import ROOT, require, sha, source_digest


def audit(folder):
    doc = json.loads((folder / "run.json").read_text())
    require(
        doc["source_sha256"] == source_digest(), "Experiment source differs from report"
    )
    path = folder / "requests.csv.gz"
    require(doc["samples_sha256"] == sha(path.read_bytes()), "Samples changed")
    seen = defaultdict(dict)
    with gzip.open(path, "rt") as f:
        for row in csv.DictReader(f):
            block = seen[row["phase"]]
            n = int(row["sequence"])
            require(n not in block and n % 8 == int(row["client"]), "Bad sequence")
            require(int(row["valid"]) == 1, "Unexpected response")
            block[n] = int(row["latency_us"])
    sizes = dict(
        unindexed=400,
        indexed=400,
        recheck=400,
        orders_1k=960,
        orders_10k=960,
        search=1600,
        sustained=3000,
    )
    require(
        sizes.keys() == seen.keys() == doc["http"]["stages"].keys(), "Unexpected phases"
    )
    for name, block in seen.items():
        stats = doc["http"]["stages"][name]
        require(
            set(block) == set(range(sizes[name])) and len(block) == stats["count"], name
        )
        require(stats["errors"] == 0 and min(block.values()) > 0, name)
        for q in [50, 95, 99]:
            value = sorted(block.values())[math.ceil(len(block) * q / 100) - 1]
            require(value / 1000 == stats[f"p{q}_ms"], f"{name} percentile {q}")
    require(
        doc["http"]["clients"] == 8 and doc["http"]["warmup_per_client"] == 10,
        "Client count",
    )
    require("catalog_idx" in doc["http"]["plans"]["after"], "Index plan")
    pay = doc["payments"]
    require(pay["parallel"]["jvms"] == 2, "Worker count")
    require(
        pay["parallel"]["responses"] == {"POSTED": 1, "REPLAY": 23}, "Concurrent result"
    )
    expected = {
        "parallel": (1, 0),
        "sequential_100": (1, 0),
        "amount_mismatch": (0, 1),
        "currency_mismatch": (0, 2),
        "late_payment": (0, 1),
        "second_capture": (1, 1),
        "cross_order": (0, 1),
        "before_retry": (0, 0),
        "after_retry": (1, 0),
    }
    for name, (ledger, review) in expected.items():
        record = pay[name]
        state = "paid" if ledger else "cancelled" if name == "late_payment" else "open"
        require(
            (record["order"], record["ledger"], record["outbox"], record["review"])
            == (state, ledger, ledger, review),
            name,
        )
    dr = doc["recovery"]
    require(
        dr["rows"] == dict(orders=10007, product=50000, ledger=4, outbox=4, review=5),
        "Row counts",
    )
    require(
        dr["files_checked"] == 24
        and dr["invariant_errors"] == 0
        and dr["corrupt_copy_rejected"],
        "DR",
    )
    print(
        f"PASS · source and sample checksums, {sum(sizes.values())} requests, 21 percentiles, payment and recovery assertions"
    )
    return doc


if __name__ == "__main__":
    audit(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "reports")

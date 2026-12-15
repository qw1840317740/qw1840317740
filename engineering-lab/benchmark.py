"""Closed-loop loopback HTTP. Record even failed requests. No external target."""

import concurrent.futures
import http.client
import json
import math
import threading
import time

from exercise import service
from sandbox import require


def expected(route, n):
    if route == "catalog":
        return [i * 1000 + n % 1000 for i in range(49, 29, -1)]
    if route == "search":
        return list(range((n % 500) * 100, (n % 500) * 100 + 20))
    return [1000 + n % 10000]


def summary(samples, elapsed):
    durations = sorted(row[-1] for row in samples)

    def quantile(q):
        return durations[math.ceil(q * len(samples)) - 1] / 1000

    return {
        "count": len(samples),
        "errors": sum(not row[-2] for row in samples),
        "p50_ms": quantile(0.5),
        "p95_ms": quantile(0.95),
        "p99_ms": quantile(0.99),
        "wall_s": round(elapsed, 3),
        "requests_s": round(len(samples) / elapsed, 1),
    }


def phase(port, name, route, count, clients, rows, pause=0):
    gate = threading.Barrier(clients, timeout=30)

    def worker(i):
        client = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
        data = []

        def read(n):
            start = time.perf_counter_ns()
            try:
                client.request("GET", f"/{route}?{n}")
                response = client.getresponse()
                body = response.read()
                duration = (time.perf_counter_ns() - start) // 1000
                ok = response.status == 200 and json.loads(body) == expected(route, n)
            except (OSError, http.client.HTTPException, ValueError):
                client.close()
                ok = False
                duration = (time.perf_counter_ns() - start) // 1000
            return name, i, n, int(ok), duration

        try:
            for n in range(10):
                require(read(i + n)[-2], "Bad warm-up response")
            gate.wait()
            begin = time.perf_counter()
            for n in range(i, count, clients):
                if pause:
                    time.sleep(pause)
                data.append(read(n))
            return begin, time.perf_counter(), data
        finally:
            client.close()

    with concurrent.futures.ThreadPoolExecutor(max_workers=clients) as pool:
        parts = list(pool.map(worker, range(clients)))
    elapsed = max(end for _, end, _ in parts) - min(start for start, _, _ in parts)
    points = [r for _, _, data in parts for r in data]
    rows.extend(points)
    result = summary(points, elapsed)
    print(name, result, flush=True)
    require(
        len(points) == count and result["errors"] == 0, f"Response check failed: {name}"
    )
    return result


def run_reads(db, java, rows):
    result = {}
    plans = {}

    def plan():
        return (
            db.sql(
                "EXPLAIN FORMAT=TREE SELECT id FROM product WHERE category=42 ORDER BY id DESC LIMIT 20"
            )
            .replace("\\n", "\n")
            .strip()
        )

    with service(java, db) as port:
        result["orders_1k"] = phase(port, "orders_1k", "orders", 960, 8, rows)
        db.sql(
            "INSERT INTO orders SELECT 1000+id,500,'JPY','open' FROM product WHERE id BETWEEN 1000 AND 9999"
        )
        result["orders_10k"] = phase(port, "orders_10k", "orders", 960, 8, rows)
        # Same warmed JVM, category sequence and concurrency in both measured arms.
        plans["before"] = plan()
        result["unindexed"] = phase(port, "unindexed", "catalog", 400, 8, rows)
        db.sql(
            "CREATE INDEX catalog_idx ON product(category,id); ANALYZE TABLE product;"
        )
        plans["after"] = plan()
        require("catalog_idx" in plans["after"], "Compound index not chosen")
        result["indexed"] = phase(port, "indexed", "catalog", 400, 8, rows)
        result["search"] = phase(port, "search", "search", 1600, 8, rows)
        # Repeat baseline to expose any large first-run/JIT bias.
        db.sql("DROP INDEX catalog_idx ON product; ANALYZE TABLE product;")
        result["recheck"] = phase(port, "recheck", "catalog", 400, 8, rows)
        db.sql("CREATE INDEX catalog_idx ON product(category,id)")
        result["sustained"] = phase(
            port, "sustained", "orders", 3000, 8, rows, pause=0.08
        )
    return {"clients": 8, "warmup_per_client": 10, "stages": result, "plans": plans}

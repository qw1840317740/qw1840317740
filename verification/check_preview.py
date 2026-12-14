"""Exercise the Branch Map CLI and local HTTP preview using a disposable map."""
import argparse
from http.client import HTTPConnection
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase


def check(repo, work):
    script = repo / "skills/branch-map/scripts/branch_map.py"
    model = work / "map.json"
    output = work / "preview"
    cli = [sys.executable, str(script)]
    expect = TestCase()

    def render(label, target="A"):
        data = {
            "nodes": [{"id": "ROOT", "label": "Plan"}, {"id": "A", "label": label}],
            "edges": [{"from": "ROOT", "to": target}],
        }
        model.write_text(json.dumps(data), encoding="utf-8")
        return subprocess.run(
            [*cli, "render", str(model), str(output)],
            capture_output=True, text=True, timeout=70,
        )

    first = render("Prototype")
    first.check_returncode()
    snapshot = Path(first.stdout.strip())
    original = snapshot.read_bytes()
    expect.assertEqual(original, (output / "latest.png").read_bytes())

    # Port 0 lets the OS choose a free loopback port. The CLI announces it on stdout.
    process = subprocess.Popen(
        [*cli, "serve", str(output), "--host", "127.0.0.1", "--port", "0"],
        stdout=subprocess.PIPE, text=True,
    )
    try:
        port = int(process.stdout.readline().split()[-1])

        def fetch(status, previous=None):
            headers = {"If-None-Match": previous} if previous else {}
            conn = HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                conn.request("GET", "/latest-map.html", headers=headers)
                response = conn.getresponse()
                expect.assertEqual(response.status, status)
                tag = response.getheader("ETag")
                expect.assertTrue(tag)
                return tag, response.read()
            finally:
                conn.close()

        old, page = fetch(200)
        expect.assertIn(b"Prototype", page)
        expect.assertEqual(fetch(304, old), (old, b""))
        print("PASS  First view 200, unchanged 304 with an empty body")

        render("Pilot").check_returncode()
        new, page = fetch(200, old)
        expect.assertNotEqual(new, old)
        expect.assertIn(b"Pilot", page)
        expect.assertNotEqual((output / "latest.png").read_bytes(), original)
        expect.assertEqual(snapshot.read_bytes(), original)
        print("PASS  Edited map 200 with a new ETag, original PNG unchanged")

        invalid = render("Rejected", target="MISSING")
        expect.assertNotEqual(invalid.returncode, 0)
        expect.assertIn("MISSING", invalid.stderr)
        expect.assertEqual(fetch(200), (new, page))
        print("PASS  Invalid edge rejected, last good preview preserved")
    finally:
        process.terminate()
        process.wait(timeout=5)
        process.stdout.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="Local checkout of branch-map")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        check(args.repo.resolve(), Path(directory))

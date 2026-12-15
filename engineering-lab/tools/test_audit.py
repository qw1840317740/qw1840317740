"""Negative controls. Each test mutates an isolated copy of the evidence."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from audit import ROOT, audit


class NegativeControls(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        for name in ("run.json", "requests.csv.gz"):
            shutil.copy(ROOT / "reports" / name, self.folder)
        self.path = self.folder / "run.json"
        self.doc = json.loads(self.path.read_text())

    def rejects(self, reason):
        self.path.write_text(json.dumps(self.doc))
        with self.assertRaisesRegex(AssertionError, reason):
            audit(self.folder)

    def test_wrong_tail(self):
        self.doc["http"]["stages"]["indexed"]["p95_ms"] = 0.1
        self.rejects("indexed percentile 95")

    def test_lost_event(self):
        self.doc["payments"]["after_retry"]["outbox"] = 0
        self.rejects("after_retry")

    def test_incomplete_restore(self):
        self.doc["recovery"]["files_checked"] = 23
        self.rejects("DR")

    def test_edited_sample_file(self):
        with (self.folder / "requests.csv.gz").open("ab") as f:
            f.write(b"changed")
        self.rejects("Samples changed")


if __name__ == "__main__":
    unittest.main()

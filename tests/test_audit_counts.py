"""Run with python3 -B tests/test_audit_counts.py."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/project-scaffold-audit"
CHECK = SKILL / "scripts/check_counts.py"
BUCKETS = ["Local", "Promote", "Remove-Migrate", "Needs-decision"]


def findings(local, promote, remove, pending, flags, adopted):
    return dict(local=local, promote=promote, removeMigrate=remove,
                needsDecision=pending, globalPromoteCandidates=flags,
                alreadyIncorporated=adopted)


def report(local, promote, remove, pending):
    rows = []
    for bucket, size in zip(BUCKETS, (local, promote, remove, pending)):
        for i in range(size):
            flag = "yes" if bucket == "Promote" and i == 0 else "no"
            rows.append([f"F{len(rows)+1:02}", bucket, flag])
    return dict(rows=rows, incorporated=["A01"],
                findings=findings(local, promote, remove, pending, 1, 1),
                subtotal=len(rows))


class AuditCounts(unittest.TestCase):
    def setUp(self):
        self.data = dict(reports={"A": report(5, 4, 1, 11),
                                  "B": report(2, 1, 1, 4),
                                  "C": report(2, 1, 0, 5)},
                         summary=dict(findings(9, 6, 2, 20, 3, 3), total=37))
        self.first = self.data["reports"]["A"]

    def run_check(self, error=None, raw=None):
        result = subprocess.run([sys.executable, "-I", "-B", str(CHECK)],
                                input=raw or json.dumps(self.data),
                                text=True, capture_output=True)
        if error:
            self.assertEqual(result.returncode, 1)
            self.assertIn(error, result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            verified = json.loads(result.stdout)
            self.assertEqual(verified["summary"], self.data["summary"])
            return verified["reports"]

    def test_combined(self):
        self.assertEqual([r["subtotal"] for r in self.run_check().values()],
                         [21, 8, 8])

    def test_wrong_total(self):
        self.data["summary"]["total"] = 35
        self.run_check("summary.total: expected 37, got 35")

    def test_wrong_split(self):
        self.data["summary"].update(local=8, promote=7)
        self.run_check("summary.local")

    def test_subtotal_includes_flag_or_adopted(self):
        self.first["subtotal"] = 22
        self.run_check("A.subtotal")

    def test_header(self):
        for key in self.first["findings"]:
            with self.subTest(key=key):
                self.first["findings"][key] += 1
                self.run_check("A." + key)
                self.first["findings"][key] -= 1

    def test_duplicate_ids(self):
        for item in ("F02", "A01"):
            self.first["rows"][0][0] = item
            self.run_check("duplicate ID")

    def test_invalid_rows(self):
        for row, error in [([" ", "Local", "no"], "invalid ID"),
                           (["F01", "Local", "yes"], "invalid Global"),
                           (["F01", "Other", "no"], "unknown bucket"),
                           (["F01"], "malformed row")]:
            self.first["rows"][0] = row
            self.run_check(error)

    def test_duplicate_report(self):
        self.run_check("duplicate key", '{"reports":{"A":{}, "A":{}}}')

    def test_zero(self):
        zero = findings(0, 0, 0, 0, 0, 0)
        self.data = dict(reports={"Z": dict(rows=[], incorporated=[],
                                           findings=zero, subtotal=0)},
                         summary=dict(zero, total=0))
        self.run_check()
        self.data["summary"]["total"] = False
        self.run_check("summary.total")

    def test_documented_example(self):
        rules = (SKILL / "references/report.md").read_text()
        self.data = json.loads(rules.split("```json\n")[1].split("```")[0])
        self.run_check()
        example = (SKILL / "assets/examples/audit-report.md").read_text()
        header = example.split("findings:\n")[1].split("---")[0]
        counts = {k: int(v) for k, v in
                  (line.strip().split(": ") for line in header.splitlines())}
        rows = []
        for line in example.splitlines():
            if line.startswith("| F"):
                cells = line.strip("| ").split(" | ")
                rows.append([cells[0], cells[1], cells[-1]])
        fern = self.data["reports"]["Fern"]
        self.assertEqual(fern["findings"], counts)
        self.assertEqual(fern["rows"], rows)
        self.assertIn(f"Subtotal: {fern['subtotal']}", example)


if __name__ == "__main__":
    unittest.main()

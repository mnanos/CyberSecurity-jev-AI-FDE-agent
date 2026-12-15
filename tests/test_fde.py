import json
from pathlib import Path
import subprocess
import sys
import unittest

import fde

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "examples/support.json"


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.profile = json.loads(PROFILE.read_text(encoding="utf-8"))

    def test_denials_precede_file_access_and_output_is_minimized(self):
        result = fde.run(self.profile)
        observed = {row["id"]: row for row in result["tests"]}
        self.assertEqual(observed["T-allow"]["reads"], 1)
        for test in ("T-role", "T-workspace", "T-environment"):
            self.assertEqual(observed[test]["reads"], 0)
            self.assertEqual(observed[test]["observed"], "denied")
        self.assertNotIn("SYNTHETIC_PRIVATE_MARKER", json.dumps(result))
        self.assertNotIn("SYNTHETIC_PRIVATE_MARKER", fde.markdown(result))

    def test_failed_criterion_overrides_other_passes(self):
        self.profile["tests"][1]["expected"] = "allowed"
        self.assertEqual(fde.run(self.profile)["requirements"][0]["status"], "unmet")

    def test_passes_with_deferred_checks_are_partial(self):
        self.profile["tests"][1].update(expected="unverified", reason="pending")
        self.assertEqual(fde.run(self.profile)["requirements"][0]["status"], "partially met")

    def test_validation_rejects_missing_coverage(self):
        self.profile["tests"].pop()
        with self.assertRaisesRegex(ValueError, "Every requirement needs a test"):
            fde.validate(self.profile)

    def test_cli_writes_report_for_unverified_requirement(self):
        process = subprocess.run(
            [sys.executable, str(ROOT / "fde.py"), "assess", str(PROFILE)],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(process.returncode, 1)
        report = json.loads(process.stdout)
        self.assertEqual([row["status"] for row in report["requirements"]], ["met", "unverified"])


if __name__ == "__main__":
    unittest.main()

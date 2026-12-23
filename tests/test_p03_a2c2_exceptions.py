"""P03-A2C-2: unresolved academic exceptions must remain evidence gated."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"
NAMES = ("sd","smp","sma-wajib","sma-lanjut")

class TestA2C2Exceptions(unittest.TestCase):
    def test_register_is_exactly_all_unresolved_cases(self):
        expected = {}
        for name in NAMES:
            doc = json.loads((ROOT / ("a2c1b-" + name + "-competency-audit.json")).read_text(encoding="utf-8"))
            for r in doc["cases"]:
                if r["assessment_status"] != "sesuai":
                    key = (r["dataset_id"], r["indicator_number"])
                    self.assertNotIn(key, expected)
                    expected[key] = r["assessment_status"]
        register = json.loads((ROOT / "a2c2-exception-register.json").read_text(encoding="utf-8"))
        cases = register["cases"]
        actual = {(r["dataset_id"], r["indicator_number"]):r["initial_assessment"] for r in cases}
        self.assertEqual(actual, expected)
        self.assertEqual(len(cases), 24)
        self.assertEqual(register["counts"]["high_priority"], 7)
        for r in cases:
            self.assertEqual(r["resolution_status"], "open-pending-primary-item-evidence")
            self.assertIsNone(r["academic_signoff"])
            self.assertTrue(r["required_evidence"])

if __name__ == "__main__":
    unittest.main()

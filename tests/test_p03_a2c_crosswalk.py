"""P03-A2C: enforce complete provisional traceability without false verification."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content/p03"

class TestA2C(unittest.TestCase):
    def test_crosswalk_exactly_covers_source(self):
        source = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        crosswalk = json.loads((ROOT / "a2c-normative-crosswalk.json").read_text(encoding="utf-8"))
        expected = {(d["id"], i["indicator_number"]) for d in source["datasets"] for i in d["indicators"]}
        rows = crosswalk["rows"]
        actual = [(r["dataset_id"], r["indicator_number"]) for r in rows]
        self.assertEqual(len(actual), 110)
        self.assertEqual(len(set(actual)), 110)
        self.assertEqual(set(actual), expected)

    def test_no_unsubstantiated_normative_matches(self):
        crosswalk = json.loads((ROOT / "a2c-normative-crosswalk.json").read_text(encoding="utf-8"))
        for r in crosswalk["rows"]:
            self.assertEqual(r["match_status"], "unverified")
            self.assertIsNone(r["normative_reference"])
            self.assertIsNone(r["normative_element"])
            self.assertIsNone(r["normative_subelement"])
            self.assertTrue(r["portal_competency"])
            self.assertTrue(r["portal_indicator"])

if __name__ == "__main__":
    unittest.main()

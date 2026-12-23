"""P03-A2C-2B: never mark absent source questions as acquired."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C2BAcquisition(unittest.TestCase):
    def test_missing_evidence_and_full_coverage(self):
        a = json.loads((ROOT / "a2c2b-item-evidence-acquisition.json").read_text(encoding="utf-8"))
        r = json.loads((ROOT / "a2c2-exception-register.json").read_text(encoding="utf-8"))
        keys = lambda rows: {(x["dataset_id"], x["indicator_number"]) for x in rows}
        self.assertEqual(keys(a["cases"]), keys(r["cases"]))
        self.assertEqual(len(a["cases"]), 24)
        self.assertEqual(a["counts"]["acquired"], 0)
        self.assertEqual(a["counts"]["blocked"], 24)
        for x in a["cases"]:
            self.assertFalse(x["original_item_acquired"])
            self.assertIsNone(x["question_stem"])
            self.assertIsNone(x["source_capture"])
            self.assertEqual(x["verification_status"], "blocked-original-item-not-captured")

if __name__ == "__main__":
    unittest.main()

"""P03-A2C-1B: check substantive SD audit completeness and academic gate."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C1BSD(unittest.TestCase):
    def test_complete_sd_and_counts(self):
        source = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "a2c1b-sd-competency-audit.json").read_text(encoding="utf-8"))
        sd = next(d for d in source["datasets"] if d["id"] == "sd-matematika")
        rows = audit["cases"]
        self.assertEqual(len(rows), 30)
        self.assertEqual({r["indicator_number"] for r in rows}, {i["indicator_number"] for i in sd["indicators"]})
        self.assertEqual(sum(audit["counts"].values()), 30)
        self.assertEqual(audit["counts"], {"sesuai":22,"sesuai sebagian":7,"perlu verifikasi":1,"tidak sesuai":0})
        for r in rows:
            self.assertIn(r["normative_printed_page"], (13,14,15))
            self.assertTrue(r["normative_scope_paraphrase"])
            self.assertTrue(r["rationale"])
            self.assertIsNone(r["independent_academic_signoff"])

if __name__ == "__main__":
    unittest.main()

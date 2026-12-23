"""P03-A2C-1B: advanced mathematics substantive audit integrity."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C1BSMALanjut(unittest.TestCase):
    def test_advanced_review(self):
        source = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "a2c1b-sma-lanjut-competency-audit.json").read_text(encoding="utf-8"))
        data = next(d for d in source["datasets"] if d["id"] == "sma-smk-matematika-lanjut")
        rows = audit["cases"]
        self.assertEqual(len(rows), 25)
        self.assertEqual({r["indicator_number"] for r in rows}, {i["indicator_number"] for i in data["indicators"]})
        self.assertEqual(audit["counts"], {"sesuai":21,"sesuai sebagian":4,"perlu verifikasi":0,"tidak sesuai":0})
        for r in rows:
            self.assertIn(r["normative_printed_page"], (26,27,28))
            self.assertTrue(r["normative_scope_paraphrase"])
            self.assertTrue(r["rationale"])
            self.assertIsNone(r["independent_academic_signoff"])
        flags = {r["indicator_number"]:r["assessment_status"] for r in rows}
        self.assertEqual({n for n,v in flags.items() if v=="sesuai sebagian"}, {4,7,23,24})

if __name__ == "__main__":
    unittest.main()

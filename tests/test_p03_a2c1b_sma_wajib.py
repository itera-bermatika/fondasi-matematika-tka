"""Integrity and normative classification checks for SMA compulsory mathematics."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C1BSMAWajib(unittest.TestCase):
    def test_full_coverage_and_source_pages(self):
        source = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "a2c1b-sma-wajib-competency-audit.json").read_text(encoding="utf-8"))
        data = next(d for d in source["datasets"] if d["id"] == "sma-smk-matematika")
        rows = audit["cases"]
        self.assertEqual(len(rows), 25)
        self.assertEqual({r["indicator_number"] for r in rows},
                         {r["indicator_number"] for r in data["indicators"]})
        self.assertEqual(audit["counts"],
                         {"sesuai": 23, "sesuai sebagian": 2, "perlu verifikasi": 0, "tidak sesuai": 0})
        for row in rows:
            self.assertIn(row["normative_printed_page"], range(14, 19))
            self.assertTrue(row["normative_scope_paraphrase"])
            self.assertTrue(row["rationale"])
            self.assertIsNone(row["independent_academic_signoff"])
        trig = next(r for r in rows if r["indicator_number"] == 20)
        self.assertEqual(trig["normative_element"], "Trigonometri")
        self.assertEqual(trig["portal_element"], "Geometri dan Pengukuran")
        self.assertEqual(next(r for r in rows if r["indicator_number"] == 22)["normative_subelement"], "Data")
        self.assertEqual(next(r for r in rows if r["indicator_number"] == 1)["assessment_status"], "sesuai sebagian")

if __name__ == "__main__":
    unittest.main()

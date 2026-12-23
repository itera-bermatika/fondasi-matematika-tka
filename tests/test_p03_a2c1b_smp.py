"""P03-A2C-1B SMP: integrity and conservative academic-gate checks."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C1BSMP(unittest.TestCase):
    def test_complete_smp_review(self):
        source = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "a2c1b-smp-competency-audit.json").read_text(encoding="utf-8"))
        smp = next(d for d in source["datasets"] if d["id"] == "smp-matematika")
        rows = audit["cases"]
        self.assertEqual(len(rows), 30)
        self.assertEqual({r["indicator_number"] for r in rows}, {i["indicator_number"] for i in smp["indicators"]})
        self.assertEqual(audit["counts"], {"sesuai":20, "sesuai sebagian":8, "perlu verifikasi":2, "tidak sesuai":0})
        for r in rows:
            self.assertIn(r["normative_printed_page"], range(21,26))
            self.assertTrue(r["rationale"])
            self.assertTrue(r["normative_scope_paraphrase"])
            self.assertIsNone(r["independent_academic_signoff"])
        flags = {r["indicator_number"]: r["assessment_status"] for r in rows}
        self.assertEqual(flags[21], "perlu verifikasi")
        self.assertEqual(flags[30], "perlu verifikasi")

if __name__ == "__main__":
    unittest.main()

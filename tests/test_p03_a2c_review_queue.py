"""Integrity and reproducibility checks for P03-A2C academic review queue."""
import json
import unittest
from pathlib import Path
from scripts.build_p03_a2c_review import build

ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2CReviewQueue(unittest.TestCase):
    def test_review_queue_reproducible(self):
        committed = json.loads((ROOT / "a2c-competency-review-queue.json").read_text(encoding="utf-8"))
        self.assertEqual(committed, build())
        rows = committed["rows"]
        self.assertEqual(len(rows), 110)
        self.assertEqual(len({(r["dataset_id"], r["indicator_number"]) for r in rows}), 110)
        self.assertEqual({k: sum(r["dataset_id"] == k for r in rows) for k in
            ("sd-matematika","smp-matematika","sma-smk-matematika","sma-smk-matematika-lanjut")},
            {"sd-matematika":30,"smp-matematika":30,"sma-smk-matematika":25,"sma-smk-matematika-lanjut":25})
        for row in rows:
            self.assertTrue(row["portal_indicator"])
            self.assertTrue(row["portal_competency"])
            self.assertTrue(row["normative_element_candidate"])
            self.assertIsInstance(row["printed_page_start"], int)
            self.assertIsNone(row["competency_text_in_regulation"])
            self.assertEqual(row["competency_match"], "pending-manual-review")
            self.assertIsNone(row["reviewer"])

if __name__ == "__main__":
    unittest.main()

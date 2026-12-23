"""Verify A2C-1 covers exactly the 101 indicators outside nine focused reviews."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class TestA2C1(unittest.TestCase):
    def test_disjoint_and_complete(self):
        data = json.loads((ROOT / "a2c-competency-review-queue.json").read_text(encoding="utf-8"))
        prior = json.loads((ROOT / "a2c-focused-competency-review.json").read_text(encoding="utf-8"))
        current = json.loads((ROOT / "a2c1-remaining-101-review.json").read_text(encoding="utf-8"))
        key = lambda r: (r["dataset_id"], r["indicator_number"])
        all_keys = {key(r) for r in data["rows"]}
        prior_keys = {key(r) for r in prior["cases"]}
        current_keys = {key(r) for r in current["cases"]}
        self.assertEqual(len(all_keys), 110)
        self.assertEqual(len(prior_keys), 9)
        self.assertEqual(len(current_keys), 101)
        self.assertFalse(prior_keys & current_keys)
        self.assertEqual(prior_keys | current_keys, all_keys)
        for row in current["cases"]:
            self.assertTrue(row["scope_check"])
            self.assertTrue(row["portal_competency"])
            self.assertEqual(row["competency_equivalence"], "unverified")
            self.assertIsNone(row["normative_competency_verbatim"])
            self.assertIsNone(row["academic_signoff"])

if __name__ == "__main__":
    unittest.main()

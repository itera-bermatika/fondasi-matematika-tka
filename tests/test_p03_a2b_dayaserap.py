"""P03-A2B: validate imported snapshot hierarchy and traceability."""
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "content/p03/daya-serap-2025-2026.json"
EXPECTED = {"sd-matematika": 30, "smp-matematika": 30, "sma-smk-matematika": 25, "sma-smk-matematika-lanjut": 25}

class TestP03A2BDayaSerap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datasets = json.loads(DATA.read_text(encoding="utf-8"))["datasets"]

    def test_four_datasets_and_110_indicators(self):
        counts = {d["id"]: len(d["indicators"]) for d in self.datasets}
        self.assertEqual(counts, EXPECTED)
        self.assertEqual(sum(counts.values()), 110)

    def test_unique_indicator_numbers_per_subject(self):
        for d in self.datasets:
            with self.subTest(dataset=d["id"]):
                self.assertEqual(sorted(x["indicator_number"] for x in d["indicators"]), list(range(1, EXPECTED[d["id"]] + 1)))

    def test_traceability_and_percentages(self):
        for d in self.datasets:
            self.assertEqual(d["academic_year"], "2025/2026")
            self.assertEqual(d["scope"], "Nasional")
            self.assertEqual(len(d["source_sha256"]), 64)
            elements = {e["name"] for e in d["elements"]}
            subs = {(s["element"], s["name"]) for s in d["subelements"]}
            for x in d["indicators"]:
                self.assertIn(x["element"], elements)
                self.assertIn((x["element"], x["subelement"]), subs)
                for key in ("indicator", "competency"):
                    self.assertTrue(x[key].strip())
                self.assertGreaterEqual(x["percentage"], 0)
                self.assertLessEqual(x["percentage"], 100)
                self.assertFalse(x["example_question_content_captured"])

    def test_summaries_match_snapshot(self):
        by_id = {d["id"]: d for d in self.datasets}
        self.assertEqual(by_id["sd-matematika"]["participants"], 4451475)
        self.assertEqual(by_id["smp-matematika"]["participants"], 4218005)
        self.assertEqual(by_id["sma-smk-matematika"]["participants"], 3464569)
        self.assertEqual(by_id["sma-smk-matematika-lanjut"]["participants"], 400335)
        self.assertIn("Data dan Ketidakpastian", {e["name"] for e in by_id["sd-matematika"]["elements"]})

if __name__ == "__main__":
    unittest.main()

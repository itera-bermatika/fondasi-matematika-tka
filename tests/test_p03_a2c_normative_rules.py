"""Check all 110 empirical indicator records against normative subelement rules.

This test proves completeness of table-level references, NOT exact competency
equivalence. Printed pages refer to the regulation PDF, not viewer page offsets.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

class NormativeRulesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.empirical = json.loads((ROOT / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
        cls.rules = json.loads((ROOT / "a2c-normative-subelement-rules.json").read_text(encoding="utf-8"))

    def test_all_110_indicators_resolve(self):
        total = 0
        for dataset in self.empirical["datasets"]:
            mapping = self.rules["rules"][dataset["id"]]
            for item in dataset["indicators"]:
                total += 1
                key = item["subelement"]
                self.assertIn(key, mapping, f"{dataset['id']}: {key}")
                target = mapping[key]
                self.assertTrue(target[0])
                self.assertIsInstance(target[1], int)
                self.assertIn(dataset["id"], self.rules["sources"])
        self.assertEqual(total, 110)

    def test_source_coverage_and_known_differences(self):
        self.assertEqual([len(d["indicators"]) for d in self.empirical["datasets"]], [30,30,25,25])
        r = self.rules["rules"]
        self.assertEqual(r["sd-matematika"]["Penyajian dan Penggunaan Data"][0], "Data")
        self.assertEqual(r["sma-smk-matematika"]["Perbandingan Trigonometri"][0], "Trigonometri")
        self.assertEqual(r["smp-matematika"]["Bilangan real"][1], 21)
        self.assertEqual(len(self.rules["exceptions"]), 3)

if __name__ == "__main__":
    unittest.main()

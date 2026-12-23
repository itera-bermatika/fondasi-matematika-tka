import csv
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class MatrixTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads((ROOT/"content/p03/competency-matrix.json").read_text(encoding="utf-8"))
  cls.original=json.loads((ROOT/"content/tka-framework-map.json").read_text(encoding="utf-8"))
 def test_matches_preliminary_source(self):
  expected={(l["level"],e) for l in self.original["levels"] for e in l["elements"]}
  actual={(r["level"],r["element"]) for r in self.data["entries"]}
  self.assertEqual(actual,expected)
 def test_unique_ids_and_valid_provenance(self):
  rows=self.data["entries"]
  self.assertEqual(len({r["id"] for r in rows}),len(rows))
  source_ids={s["id"] for s in self.original["sources"]}
  self.assertTrue(all(r["source_id"] in source_ids and r["source_url"].startswith("https://") for r in rows))
 def test_no_unearned_verification(self):
  for r in self.data["entries"]:
   self.assertEqual(r["mapping_status"],"preliminary-source-mapping")
   self.assertEqual(r["review_status"],"unreviewed")
   self.assertIsNone(r["subelement"])
   self.assertIsNone(r["competency"])
   self.assertIsNone(r["source_section"])
  self.assertTrue(all(v["verified_competencies"]==0 for v in self.data["coverage"].values()))
 def test_csv_consistency(self):
  with (ROOT/"content/p03/competency-matrix.csv").open(encoding="utf-8",newline="") as f:rows=list(csv.DictReader(f))
  self.assertEqual({r["id"] for r in rows},{r["id"] for r in self.data["entries"]})
if __name__=="__main__":unittest.main()

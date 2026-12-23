import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class P03A2Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.data=json.loads((ROOT/"content/p03/source-audit-subelements.json").read_text(encoding="utf-8"))
 def test_unique_and_coverage(self):
  rows=self.data["entries"]
  self.assertEqual(len(rows),24)
  self.assertEqual(len({r["id"] for r in rows}),24)
  self.assertEqual({l:sum(r["level"]==l for r in rows) for l in ("SD","SMP","SMA")},{"SD":4,"SMP":10,"SMA":10})
 def test_sma_data_and_probability_are_not_reviewed(self):
  rows={r["subelement"]:r for r in self.data["entries"] if r["level"]=="SMA"}
  for key in ("Data","Peluang"):
   self.assertEqual(rows[key]["mapping_status"],"source-mapped-partial")
   self.assertEqual(rows[key]["review_status"],"academic-review-pending")
   self.assertIsNone(rows[key]["operational_competency"])
 def test_uncertainty_explicit(self):
  self.assertTrue(self.data["verification"]["limitations"])
  self.assertTrue(self.data["verification"]["not_verified"])
  self.assertTrue(self.data["unmapped"])
if __name__=="__main__":unittest.main()

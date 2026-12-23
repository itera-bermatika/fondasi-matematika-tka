import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class SourceAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.data=json.loads((ROOT/"content/p03/source-audit-subelements.json").read_text(encoding="utf-8"))
 def test_ids_and_source(self):
  entries=self.data["entries"]
  self.assertEqual(len(entries),22)
  self.assertEqual(len({e["id"] for e in entries}),len(entries))
  self.assertTrue(all(e["source_url"].startswith("https://pusmendik.kemendikdasmen.go.id/") for e in entries))
 def test_unreviewed(self):
  for e in self.data["entries"]:
   self.assertEqual(e["review_status"],"academic-review-pending")
   self.assertIsNone(e["operational_competency"])
   self.assertIsNone(e["reviewer"])
 def test_sma_gap_explicit(self):
  self.assertTrue(any(x["level"]=="SMA" and x["element"]=="Data dan Peluang" for x in self.data["unmapped"]))
 def test_levels(self):
  counts={level:sum(e["level"]==level for e in self.data["entries"]) for level in ("SD","SMP","SMA")}
  self.assertEqual(counts,{"SD":4,"SMP":10,"SMA":8})
if __name__=="__main__":unittest.main()

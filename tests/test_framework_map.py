#!/usr/bin/env python3
"""P02-E source-mapping consistency tests (offline)."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAP=json.loads((ROOT/"content/tka-framework-map.json").read_text(encoding="utf-8"))
DEMO=json.loads((ROOT/"content/examples/demo-fractions.json").read_text(encoding="utf-8"))
class FrameworkTests(unittest.TestCase):
 def test_three_levels(self):
  self.assertEqual({x["level"] for x in MAP["levels"]},{"SD","SMP","SMA"})
 def test_unique_source_ids(self):
  ids=[x["id"] for x in MAP["sources"]]
  self.assertEqual(len(ids),len(set(ids)))
 def test_references_exist(self):
  ids={x["id"] for x in MAP["sources"]}
  for level in MAP["levels"]: self.assertIn(level["source_id"],ids)
  for audit in MAP["content_audit"]: self.assertIn(audit["source_id"],ids)
 def test_demo_remains_draft(self):
  self.assertEqual(DEMO["status"],"draft")
  self.assertEqual(DEMO["source_refs"],[])
 def test_audit_references_demo(self):
  audit=next(x for x in MAP["content_audit"] if x["unit_id"]==DEMO["id"])
  self.assertEqual(audit["level"],DEMO["level"])
  self.assertEqual(audit["publication_decision"],"retain-draft")
 def test_official_urls(self):
  for source in MAP["sources"]:
   self.assertTrue(source["url"].startswith("https://pusmendik.kemendikdasmen.go.id/"))
if __name__=="__main__":unittest.main()

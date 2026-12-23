#!/usr/bin/env python3
"""P03 blueprint contract checks: planning artifacts only."""
import csv
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class BlueprintTests(unittest.TestCase):
 def test_packages_present(self):
  doc=(ROOT/"docs/P03_BLUEPRINT_v0.1.md").read_text(encoding="utf-8")
  for label in ("P03-A","P03-B","P03-C","P03-D","P03-E","P03-F","P03-G","P03-RC"):
   with self.subTest(label=label):self.assertIn(label,doc)
 def test_decision_registry(self):
  with (ROOT/"docs/P03_DECISION_REGISTER.csv").open(encoding="utf-8",newline="") as fh:
   rows=list(csv.DictReader(fh))
  self.assertEqual({r["id"] for r in rows},{f"D-P03-{i:02d}" for i in range(1,7)})
  self.assertTrue(all(r["status"]=="OPEN" for r in rows))
 def test_frozen_boundary(self):
  doc=(ROOT/"docs/P03_BLUEPRINT_v0.1.md").read_text(encoding="utf-8")
  self.assertIn("release/p02-rc",doc)
  self.assertIn("main",doc)
  self.assertIn("tidak",doc.lower())
if __name__=="__main__":unittest.main()

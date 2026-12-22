#!/usr/bin/env python3
"""P02-RC-U1 static accessibility and responsive checks."""
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ResponsiveTests(unittest.TestCase):
 def test_mobile_menu_on_both_pages(self):
  for page in ("catalog.html","unit.html"):
   html=(ROOT/page).read_text(encoding="utf-8")
   with self.subTest(page=page):
    for marker in ('id="learning-menu"','aria-expanded="false"','aria-controls="learning-nav"','id="learning-nav"','assets/js/learning-nav.js','name="viewport"'):
     self.assertIn(marker,html)
 def test_css_responsive_and_focus(self):
  css=(ROOT/"assets/css/learning.css").read_text(encoding="utf-8")
  for marker in ("@media(max-width:760px)","min-height:44px","focus-visible","grid-template-columns:minmax(0,1fr)"):
   self.assertIn(marker,css)
 def test_menu_esc_and_outside_close(self):
  js=(ROOT/"assets/js/learning-nav.js").read_text(encoding="utf-8")
  for marker in ('e.key==="Escape"',"document.addEventListener(\"click\"","mq.addEventListener"):
   self.assertIn(marker,js)
if __name__=="__main__":unittest.main()

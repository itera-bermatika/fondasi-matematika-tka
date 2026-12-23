#!/usr/bin/env python3
"""R8F29 regression: stdlib-only source-level checks (not browser/NVDA tests)."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
P03 = ROOT / "content" / "p03"
NEW = P03 / "a3-r8f28-student-learning-preview.html"
OLD = P03 / "a3-r8f5-visual-test-harness.html"

class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicate_ids = set()
        self.anchors = []
        self.images = []
        self.labels = []
        self.textareas = []
        self.buttons = []
        self.scripts = []
        self.sections = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicate_ids.add(a["id"])
            self.ids.add(a["id"])
        if tag == "a":
            self.anchors.append(a)
        if tag == "img":
            self.images.append(a)
        if tag == "label":
            self.labels.append(a)
        if tag == "textarea":
            self.textareas.append(a)
        if tag == "button":
            self.buttons.append(a)
        if tag == "section" or tag == "article":
            self.sections.append(a)

class R8F29(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = NEW.read_text(encoding="utf-8")
        cls.old = OLD.read_text(encoding="utf-8")
        cls.dom = Scan()
        cls.dom.feed(cls.html)
        cls.old_dom = Scan()
        cls.old_dom.feed(cls.old)

    def test_pages_and_sections(self):
        self.assertFalse(self.dom.duplicate_ids)
        self.assertTrue({"sd", "smp", "main"}.issubset(self.dom.ids))
        self.assertTrue({"sd", "smp"}.issubset({a.get("href", "")[1:] for a in self.dom.anchors if a.get("href", "").startswith("#")}))
        self.assertIn('lang="id"', self.html)

    def test_answers_have_labels(self):
        expected = {"sd-l2", "sd-t1", "smp-p1", "smp-l1", "smp-t1"}
        self.assertEqual({x.get("id") for x in self.dom.textareas}, expected)
        self.assertTrue(expected.issubset({x.get("for") for x in self.dom.labels}))

    def test_assets_and_alternatives(self):
        self.assertGreaterEqual(len(self.dom.images), 3)
        for img in self.dom.images:
            self.assertTrue(img.get("alt"))
            src = img.get("src", "")
            self.assertFalse(src.startswith(("http:", "https:", "/")))
            self.assertTrue((P03 / src).is_file(), src)

    def test_math_and_exercise_guardrails(self):
        for phrase in ["6/8 = 3/4", "2/5 = 4/10", "2x + 6 = 14", "3x + 5 = 20"]:
            self.assertIn(phrase, self.html)
        self.assertNotIn("9/12 = 3/4", self.html)
        self.assertNotIn("3x + 5 = 20 →", self.html)
        self.assertNotIn("4x + 7 = 31 →", self.html)

    def test_export_source_contract(self):
        self.assertIn('id="save"', self.html)
        self.assertIn('id="save-status"', self.html)
        for token in ["addEventListener", "URL.createObjectURL", "Blob(", "a.download", "URL.revokeObjectURL"]:
            self.assertIn(token, self.html)
        self.assertNotRegex(self.html, r"(?i)\b(fetch\s*\(|XMLHttpRequest|localStorage|sessionStorage)\b")

    def test_baseline_preserved(self):
        self.assertEqual(len(self.old_dom.images), 4)
        self.assertIn("SD — Latihan L2", self.old)
        self.assertIn("SMP — Operasi setara", self.old)
        for a in self.old_dom.images:
            self.assertTrue((P03 / a["src"]).is_file(), a["src"])

    def test_accessibility_source_hooks(self):
        self.assertIn('class="skip"', self.html)
        self.assertIn('href="#main"', self.html)
        self.assertIn("focus-visible", self.html)
        self.assertIn('role="status"', self.html)
        self.assertIn('aria-live="polite"', self.html)
        self.assertIn('role="img"', self.html)

if __name__ == "__main__":
    unittest.main(verbosity=2)

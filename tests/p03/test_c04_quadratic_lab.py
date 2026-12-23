"""P03-C04 static regression checks; run: python -m unittest tests/p03/test_c04_quadratic_lab.py"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = (ROOT / "content/p03/c04-sma-quadratic-interactive-lab.html").read_text(encoding="utf-8")


class QuadraticLabStaticChecks(unittest.TestCase):
    def test_standalone_html(self):
        self.assertIn('<html lang="id">', HTML)
        self.assertIn('name="viewport"', HTML)
        self.assertNotIn('<script src=', HTML)
        self.assertNotIn('fetch(', HTML)

    def test_controls_and_reactive_values(self):
        for element in ('a', 'b', 'c', 'domain', 'reset', 'curve', 'symmetry',
                        'vertexDot', 'values', 'rangeText', 'codomainText'):
            self.assertRegex(HTML, rf'id="{element}"')
        self.assertIn("addEventListener('input',render)", HTML)

    def test_domain_and_codomain_distinction(self):
        self.assertIn("mode==='real'", HTML)
        self.assertIn("'ℝ'", HTML)
        self.assertIn('new Set(outputs)', HTML)
        self.assertIn("up?'['", HTML)

    def test_quadratic_guard_and_vertex(self):
        self.assertIn('if(a===0)', HTML)
        self.assertIn('vX=-b/(2*a)', HTML)
        self.assertIn('vY=val(a,b,c,vX)', HTML)

    def test_accessibility(self):
        for term in ('class="skip"', 'aria-labelledby="svgtitle svgdesc"',
                     'role="status"', 'aria-live="polite"', '<caption id="tableCaption"',
                     'focus-visible', 'replaceChildren'):
            self.assertIn(term, HTML)

    def test_draft_no_auto_scoring(self):
        self.assertIn('NOT_FOR_STUDENT_PILOT', HTML)
        self.assertIn('DO_NOT_FREEZE / NO_GO', HTML)
        self.assertNotIn('localStorage', HTML)
        self.assertNotIn('sessionStorage', HTML)


if __name__ == "__main__":
    unittest.main()

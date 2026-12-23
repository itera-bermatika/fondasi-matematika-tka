#!/usr/bin/env python3
"""R8F43 content consistency checks; do not equate static PASS with academic approval."""
from pathlib import Path
import re
import unittest

BASE = Path(__file__).resolve().parents[2] / "content" / "p03"
PAGE = (BASE / "a3-r8f28-student-learning-preview.html").read_text(encoding="utf-8")
LESSON = (BASE / "a3-r8f27-student-pilot-lessons.md").read_text(encoding="utf-8")
RUBRIC = (BASE / "a3-r8f27-pedagogical-review-and-release-gates.md").read_text(encoding="utf-8")

class AssessmentConsistency(unittest.TestCase):
    def test_sd_optional_whole_size_concept_both_sources(self):
        for source in (PAGE, LESSON):
            self.assertRegex(source, r"(?i)(berbeda ukuran|berukuran lebih besar daripada)")
            self.assertRegex(source, r"(?i)luas daerah.*diarsir")
            self.assertRegex(source, r"(?i)pecahan.*keseluruhan")

    def test_smp_optional_two_sided_equation_both_sources(self):
        for source in (PAGE, LESSON):
            self.assertRegex(source, r"2\s*\(x\s*\+\s*3\)\s*=\s*x\s*\+\s*11")
            self.assertRegex(source, r"(?i)mengurangi.*x.*kedua ruas")
            self.assertRegex(source, r"(?i)substitusi|periksa")

    def test_optional_enrichment_not_scored(self):
        self.assertIn("opsional, belum dinilai", PAGE.lower())
        self.assertIn("opsional, belum diskor", LESSON.lower())
        self.assertIn("SMP L1 (total 4 poin", RUBRIC)
        self.assertIn("SMP T1 (total 4 poin", RUBRIC)

    def test_l1_rubric_does_not_award_copying_given_equation(self):
        section = RUBRIC.split("**SMP L1 (total 4 poin", 1)[1].split("**SMP T1", 1)[0]
        self.assertIn("tidak menghasilkan poin", RUBRIC)
        self.assertIn("pengurangan", section)
        self.assertIn("pembagian", section)
        self.assertIn("substitusi", section)

    def test_export_and_fields_unchanged(self):
        ids = ("sd-l2", "sd-t1", "smp-p1", "smp-l1", "smp-t1")
        self.assertEqual(set(re.findall(r'<textarea\s+id="([^"]+)"', PAGE)), set(ids))
        self.assertIn('a.download="catatan-belajar-r8f28.txt"', PAGE)
        self.assertIn('id="save"', PAGE)

    def test_draft_and_no_student_answer_key(self):
        self.assertIn("DRAF / NO_GO", PAGE)
        self.assertIn("tidak diperiksa otomatis", PAGE)
        self.assertNotIn("kunci jawaban", PAGE.lower())

if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""R8F34 post-remediation contract tests; static source checks, not academic signoff."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2] / "content" / "p03"
HTML = ROOT / "a3-r8f28-student-learning-preview.html"
LESSON = ROOT / "a3-r8f27-student-pilot-lessons.md"
RUBRIC = ROOT / "a3-r8f27-pedagogical-review-and-release-gates.md"

class PostRemediation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = HTML.read_text(encoding="utf-8")
        cls.lesson = LESSON.read_text(encoding="utf-8")
        cls.rubric = RUBRIC.read_text(encoding="utf-8")

    def test_sd_four_distinct_evidence_categories(self):
        for phrase in ("secara verbal/tertulis dengan kata-kata", "notasi pecahan awal",
                       "bentuk pecahan paling sederhana", "pembagian pembilang dan penyebut",
                       "jangan memberikan skor ganda"):
            self.assertIn(phrase, self.rubric)

    def test_sd_prompts_request_verbal_evidence(self):
        self.assertIn("Sebutkan dengan kata-kata banyak petak diarsir", self.page)
        self.assertIn("Sebutkan banyak petak diarsir dan jumlah seluruh petak dengan kata-kata", self.page)
        self.assertIn("Sebutkan dengan kata-kata jumlah petak diarsir", self.lesson)

    def test_smp_diagnosis_synchronized(self):
        for text in (self.page, self.lesson, self.rubric):
            self.assertIn("2x = 14", text)
        self.assertIn("Identifikasi kesalahan", self.page)
        self.assertIn("prinsip kesetaraan", self.page)

    def test_scope_is_explicitly_internal(self):
        self.assertIn("kode internal proyek", self.rubric)
        self.assertIn("TOPIC", "TOPIC_ONLY_VERIFIED")
        self.assertIn("bukan kode kompetensi resmi", self.rubric)
        self.assertIn("pusmendik.kemdikbud.go.id/tka", self.rubric)

    def test_answer_export_contract_preserved(self):
        for id in ("sd-l2", "sd-t1", "smp-p1", "smp-l1", "smp-t1"):
            self.assertIn('id="'+id+'"', self.page)
            self.assertIn('for="'+id+'"', self.page)
        self.assertIn('catatan-belajar-r8f28.txt', self.page)

if __name__ == "__main__":
    unittest.main(verbosity=2)

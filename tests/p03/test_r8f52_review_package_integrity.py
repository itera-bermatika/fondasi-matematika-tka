#!/usr/bin/env python3
"""Static pre-assignment contract; does not grant academic approval."""
import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "content/p03"
BASE = "6f590715afd9a3102329dc96fdc2998a8bb83705"
FIELDS = ["record_type","record_id","unit","reviewer_name","reviewer_expertise","independence_confirmed","invitation_date","acceptance_date","due_date","baseline_commit","review_form_received_date","concept_score_0_2","alignment_score_0_2","total_score_0_12","finding_priority","finding_description","evidence_reference","owner","fix_commit","recheck_status","reviewer_decision","signoff_date","workflow_status"]

class ReviewerPackageIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (P / "a3-r8f38-review-tracking.csv").open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            cls.columns = reader.fieldnames
            cls.rows = list(reader)
        cls.pack = (P / "a3-r8f38-independent-reviewer-assignment-pack.md").read_text(encoding="utf-8")
        cls.form = (P / "a3-r8f35-independent-academic-review-form.md").read_text(encoding="utf-8")
        cls.lessons = (P / "a3-r8f27-student-pilot-lessons.md").read_text(encoding="utf-8")
        cls.preview = (P / "a3-r8f28-student-learning-preview.html").read_text(encoding="utf-8")
        cls.rubric = (P / "a3-r8f27-pedagogical-review-and-release-gates.md").read_text(encoding="utf-8")

    def test_csv_schema_and_exact_assignments(self):
        self.assertEqual(self.columns, FIELDS)
        self.assertEqual(len(self.rows), 2)
        self.assertEqual({r["record_id"] for r in self.rows}, {"AR-SD-01","AR-SMP-01"})
        self.assertEqual({r["unit"] for r in self.rows}, {"SD Pecahan Senilai","SMP Persamaan Linear Satu Variabel"})

    def test_baseline_consistency(self):
        self.assertEqual({r["baseline_commit"] for r in self.rows}, {BASE})
        self.assertGreaterEqual(self.pack.count(BASE), 2)
        self.assertNotIn("16d346ba6d5076582f96c8d0000e2c5cc1a5baf2", self.pack)

    def test_no_fabricated_review_or_invitation(self):
        allowed = {"record_type","record_id","unit","baseline_commit","workflow_status"}
        for row in self.rows:
            self.assertEqual(row["record_type"], "ASSIGNMENT")
            self.assertEqual(row["workflow_status"], "NOT_ASSIGNED")
            self.assertTrue(all(not value for key,value in row.items() if key not in allowed))

    def test_form_has_six_dimensions_and_no_scores(self):
        for term in ("Ketepatan konsep","Representasi visual","Urutan pedagogis","Kesesuaian kompetensi resmi","Validitas latihan","Aksesibilitas"):
            self.assertIn(term, self.form)
        self.assertIn("UNREVIEWED", self.form)
        self.assertIn("2", self.form)

    def test_student_and_rubric_sources_exist(self):
        for name, source in (("lessons",self.lessons),("preview",self.preview),("rubric",self.rubric)):
            with self.subTest(source=name):
                self.assertGreater(len(source), 1000)
        for token in ("sd-l2","sd-t1","smp-p1","smp-l1","smp-t1"):
            self.assertIn(token, self.preview)

    def test_packet_stays_draft_and_clean(self):
        self.assertIn("NOT_SENT", self.pack)
        self.assertIn("DO_NOT_FREEZE / NO_GO", self.pack)
        self.assertNotIn("\\n\\n", self.pack)
        self.assertIn("a3-r8f35-independent-academic-review-form.md", self.pack)

if __name__ == "__main__":
    unittest.main()

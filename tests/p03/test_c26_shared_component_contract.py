"""P03-C26: shared learning-component contract without coupling math models."""
import json
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[2]
P03=ROOT/"content/p03"

class SharedContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract=json.loads((P03/"c26-shared-learning-component-contract.json").read_text(encoding="utf-8"))
        cls.linear=(P03/"c24-sma-linear-interactive-lab.html").read_text(encoding="utf-8")
        cls.quadratic=(P03/"c04-sma-quadratic-interactive-lab.html").read_text(encoding="utf-8")
    def test_four_shared_stages(self):
        self.assertEqual([v["id"] for v in self.contract["stages"]],["explore","guided","formative","reflection"])
        for label in ["Eksplorasi grafik dan tabel","Eksplorasi terbimbing","Dugaan, bukti, revisi","Refleksi diri"]:
            self.assertIn(label,self.linear)
    def test_formative_fields_and_reflection(self):
        for html in (self.linear,self.quadratic):
            for term in ["dugaan","bukti","revisi"]:
                self.assertIn(term,html.lower())
            self.assertIn("bukan skor",html.lower())
        self.assertEqual(len(self.contract["reflection_criteria"]),4)
        self.assertIn("Dugaan menyatakan hubungan matematis yang dapat diuji.",self.linear)
    def test_math_remains_topic_specific(self):
        self.assertIn("f(x)=mx+k",self.linear)
        self.assertIn("fungsi kuadrat",self.quadratic.lower())
        self.assertIn("constant_function_range",self.contract["topic_specific"]["linear"])
        self.assertIn("vertex",self.contract["topic_specific"]["quadratic"])
    def test_no_auto_grading_policy(self):
        self.assertFalse(self.contract["policy"]["auto_scoring"])
        self.assertFalse(self.contract["policy"]["auto_correctness"])
        self.assertFalse(self.contract["policy"]["persistent_storage"])
        self.assertFalse(self.contract["policy"]["student_pilot"])

if __name__=="__main__":
    unittest.main()

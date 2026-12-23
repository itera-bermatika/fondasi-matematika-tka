"""P03-C24: standalone linear-function lab browser regressions."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c24-sma-linear-interactive-lab.html").as_uri()

class LinearBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
    def setUp(self):
        self.page=self.browser.new_page(viewport={"width":1280,"height":800})
        self.errors=[]
        self.page.on("pageerror",lambda error:self.errors.append(str(error)))
        self.page.goto(URL)
    def tearDown(self):
        self.assertEqual(self.errors,[])
        self.page.close()
    def test_default_linear(self):
        self.assertIn("f(x) = 2x + 1",self.page.locator("#formulaLinear").inner_text())
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: ℝ")
        self.assertEqual(self.page.locator("#interceptText").inner_text(),"Titik potong sumbu y: (0, 1).")
        self.assertEqual(self.page.locator("#linearValues tr").count(),5)
    def test_zero_slope_range_singleton(self):
        self.page.locator("#m").fill("0")
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: {1}")
        self.assertIn("konstan",self.page.locator("#slopeText").inner_text())
    def test_discrete_domain_and_range(self):
        self.page.locator("#domainLinear").select_option("discrete")
        self.assertEqual(self.page.locator("#plotLine").get_attribute("d"),"")
        self.assertEqual(self.page.locator("#plotPoints circle").count(),5)
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: {−3, −1, 1, 3, 5}")
        self.assertEqual(self.page.locator("#codomainTextLinear").inner_text(),"Kodomain: ℝ")
    def test_negative_slope(self):
        self.page.locator("#m").fill("-2")
        self.assertIn("negatif",self.page.locator("#slopeText").inner_text())
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: ℝ")
    def test_guided_help_progression_and_edit_reset(self):
        self.page.locator("#linearGuideCheck").click()
        self.assertIn("Tuliskan dulu",self.page.locator("#linearGuideFeedback").inner_text())
        self.page.locator("#linearGuideAnswer").fill("Saya membandingkan dua nilai gradien.")
        self.page.locator("#linearGuideCheck").click()
        self.assertIn("m=2",self.page.locator("#linearGuideFeedback").inner_text())
        self.page.locator("#linearGuideCheck").click()
        self.assertIn("x=−1,0,1",self.page.locator("#linearGuideFeedback").inner_text())
        self.page.locator("#linearGuideAnswer").fill("Catatan diperbaiki.")
        self.assertTrue(self.page.locator("#linearGuideFeedback").is_hidden())
    def test_formative_and_reflection_non_scoring(self):
        self.page.locator("#linearFormCheck").click()
        self.assertIn("Lengkapi bagian dugaan, bukti, revisi",self.page.locator("#linearFormFeedback").inner_text())
        for id in ["linearClaim","linearEvidence","linearRevision"]:
            self.page.locator("#"+id).fill("Alasan dan contoh matematika yang perlu diperiksa.")
        self.page.locator("#linearReflectClaim").check()
        self.page.locator("#linearFormCheck").click()
        self.assertIn("1 dari 4 indikator",self.page.locator("#linearFormFeedback").inner_text())
        self.assertIn("bukan skor",self.page.locator("#linearFormFeedback").inner_text())
        self.page.locator("#linearFormClear").click()
        self.assertEqual(self.page.locator("#linearClaim").input_value(),"")
        self.assertFalse(self.page.locator("#linearReflectClaim").is_checked())
    def test_no_persistence_after_reload(self):
        self.page.locator("#linearClaim").fill("Dugaan lokal")
        self.page.reload()
        self.assertEqual(self.page.locator("#linearClaim").input_value(),"")
    def test_parameter_matrix_math_oracle(self):
        for m,k in [(-4,-5),(-2,3),(0,-5),(0,5),(0.5,-1.5),(4,5)]:
            self.page.locator("#m").fill(str(m))
            self.page.locator("#k").fill(str(k))
            self.page.locator("#domainLinear").select_option("discrete")
            rows=self.page.locator("#linearValues tr").all_inner_texts()
            values=[float(row.split()[1].replace("−","-")) for row in rows]
            expected=[m*x+k for x in [-2,-1,0,1,2]]
            self.assertEqual(values,expected)
            fmt=lambda x: str(int(x)) if float(x).is_integer() else str(x)
            display="{"+", ".join(fmt(v).replace("-","−") for v in sorted(set(expected)))+"}"
            self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: "+display)
            self.assertEqual(self.page.locator("#plotPoints circle").count(),5)
            self.page.locator("#domainLinear").select_option("real")
            self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: "+("{"+fmt(k).replace("-","−")+"}" if m==0 else "ℝ"))

    def test_guided_discrete_does_not_claim_continuous_line(self):
        self.page.locator("#domainLinear").select_option("discrete")
        self.assertIn("lima titik domain",self.page.locator("#linearGuidePrompt").inner_text())
        self.assertIn("jangan menganggap",self.page.locator("#linearGuidePrompt").inner_text())
        self.page.locator("#linearGuideAnswer").fill("Saya membandingkan keluaran diskret.")
        self.page.locator("#linearGuideCheck").click()
        self.assertIn("titik-titik domain",self.page.locator("#linearGuideFeedback").inner_text())
        self.page.locator("#domainLinear").select_option("real")
        self.assertTrue(self.page.locator("#linearGuideFeedback").is_hidden())
        self.assertIn("arah garis",self.page.locator("#linearGuidePrompt").inner_text())

    def test_graph_viewport_does_not_change_math_range(self):
        self.page.locator("#m").fill("4")
        self.page.locator("#k").fill("5")
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: ℝ")
        self.assertTrue(self.page.locator("#plotLine").get_attribute("d").startswith("M "))
        self.assertIn("viewport",self.page.locator("section").first.inner_text())

    def test_shared_learning_stage_navigation(self):
        targets=[("linearFlowExplore","m"),("linearFlowGuide","linearGuideAnswer"),("linearFlowFormative","linearClaim"),("linearFlowReflect","linearReflectClaim")]
        self.page.locator("#linearGuideAnswer").fill("Catatan eksplorasi gradien.")
        for button,target in targets:
            self.page.locator("#"+button).click()
            self.assertEqual(self.page.evaluate("document.activeElement.id"),target)
        self.assertEqual(self.page.locator("#linearGuideAnswer").input_value(),"Catatan eksplorasi gradien.")

    def test_shared_reflection_criteria_labels(self):
        labels=self.page.locator("#linearReflection label").all_inner_texts()
        self.assertEqual(len(labels),4)
        self.assertIn("Dugaan menyatakan hubungan matematis yang dapat diuji.",labels[0])
        self.assertIn("Hubungan bukti dan kesimpulan dijelaskan.",labels[2])

    def test_mobile_no_horizontal_overflow(self):
        for width in [320,375]:
            self.page.set_viewport_size({"width":width,"height":812})
            self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)

if __name__=="__main__":
    unittest.main()

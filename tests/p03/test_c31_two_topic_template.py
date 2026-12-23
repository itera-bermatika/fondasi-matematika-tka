"""P03-C31: verify two topics share one offline template."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()

class TwoTopicTemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
    def setUp(self):
        self.page=self.browser.new_page()
        self.errors=[]
        self.page.on("pageerror",lambda error:self.errors.append(str(error)))
    def tearDown(self):
        self.assertEqual(self.errors,[])
        self.page.close()
    def open(self,unit):
        self.page.goto(URL+"?unit="+unit)
    def test_linear_config_unchanged(self):
        self.open("linear")
        self.assertEqual(self.page.locator("html").get_attribute("data-unit-id"),"SMA-TEMPLATE-LINEAR-01")
        self.assertEqual(self.page.locator("#example tr").count(),4)
        self.assertTrue(self.page.locator("#loadError").is_hidden())
    def test_quadratic_config_and_discrete_values(self):
        self.open("quadratic")
        self.assertEqual(self.page.locator("html").get_attribute("data-unit-id"),"SMA-TEMPLATE-QUADRATIC-01")
        self.assertEqual(self.page.locator("#example tr").count(),6)
        rows=self.page.locator("#example tr").all_inner_texts()[1:]
        values=[int(row.split()[-1].replace("−","-")) for row in rows]
        self.assertEqual(values,[3,0,-1,0,3])
        self.assertIn("{−1,0,3}",self.page.locator("#exploreText").inner_text())
    def test_switching_topics_preserves_isolation(self):
        self.open("linear")
        self.page.locator("#claim").fill("Dugaan pada linear")
        self.page.get_by_role("link",name="Contoh fungsi kuadrat").click()
        self.assertEqual(self.page.locator("#claim").input_value(),"")
        self.assertEqual(self.page.locator("html").get_attribute("data-unit-id"),"SMA-TEMPLATE-QUADRATIC-01")
        self.page.get_by_role("link",name="Contoh fungsi linear").click()
        self.assertEqual(self.page.locator("#claim").input_value(),"")
    def test_quadratic_guidance_and_formative(self):
        self.open("quadratic")
        self.page.locator("#guideNote").fill("Nilai terkecil tampak pada x=2.")
        self.page.locator("#hintButton").click()
        self.assertIn("f(2)",self.page.locator("#hintText").inner_text())
        self.page.locator("#check").click()
        self.assertIn("Lengkapi bagian dugaan, bukti, revisi",self.page.locator("#feedback").inner_text())
    def test_unknown_topic_rejected(self):
        self.open("rational")
        self.assertTrue(self.page.locator("#loadError").is_visible())
        self.assertIsNone(self.page.locator("html").get_attribute("data-unit-id"))
    def test_quadratic_config_missing(self):
        self.page.route("**/c31-quadratic-template-config.js",lambda route:route.abort())
        self.open("quadratic")
        self.assertTrue(self.page.locator("#loadError").is_visible())
    def test_invalid_quadratic_example_rejected(self):
        bad="""window.FondasiQuadraticTemplate={id:'SMA-TEMPLATE-QUADRATIC-01',topic:'fungsi-kuadrat',stages:['explore','guided','formative','reflection'],title:'Contoh',explore:'Eksplorasi',guide:'Pertanyaan',hints:['Petunjuk'],example:[[0,3],[1,'not-a-number']]};"""
        self.page.route("**/c31-quadratic-template-config.js",lambda route:route.fulfill(status=200,content_type="application/javascript",body=bad))
        self.open("quadratic")
        self.assertTrue(self.page.locator("#loadError").is_visible())
        self.assertEqual(self.page.locator("#example tr").count(),0)

    def test_invalid_quadratic_hints_rejected(self):
        bad="""window.FondasiQuadraticTemplate={id:'SMA-TEMPLATE-QUADRATIC-01',topic:'fungsi-kuadrat',stages:['explore','guided','formative','reflection'],title:'Contoh',explore:'Eksplorasi',guide:'Pertanyaan',hints:[null],example:[[0,3]]};"""
        self.page.route("**/c31-quadratic-template-config.js",lambda route:route.fulfill(status=200,content_type="application/javascript",body=bad))
        self.open("quadratic")
        self.assertTrue(self.page.locator("#loadError").is_visible())

    def test_mobile_both_topics(self):
        for unit in ("linear","quadratic"):
            for width in (320,375):
                with self.subTest(unit=unit,width=width):
                    self.page.set_viewport_size({"width":width,"height":812})
                    self.open(unit)
                    self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)
    def test_no_automatic_correctness_or_score(self):
        self.open("quadratic")
        self.assertIn("bukan skor",self.page.locator("main").inner_text())
        self.assertIn("tidak",self.page.locator("main").inner_text().lower())
        self.assertTrue(self.page.evaluate("typeof FondasiLearning.inspect==='function'"))

if __name__=="__main__":
    unittest.main()

"""P03-C30: reusable offline learning template checks."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

ROOT=pathlib.Path(__file__).resolve().parents[2]/"content/p03"
URL=(ROOT/"c30-sma-multi-topic-template.html").as_uri()

class TemplateTests(unittest.TestCase):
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
        self.page.goto(URL)
    def tearDown(self):
        self.assertEqual(self.errors,[])
        self.page.close()
    def test_template_configuration_loads(self):
        self.assertEqual(self.page.locator("html").get_attribute("data-unit-id"),"SMA-TEMPLATE-LINEAR-01")
        self.assertIn("Fungsi Linear",self.page.locator("#unitTitle").inner_text())
        self.assertTrue(self.page.locator("#loadError").is_hidden())
    def test_table_uses_config_not_hardcoded_markup(self):
        self.assertEqual(self.page.locator("#example tr").count(),4)
        self.assertIn("−1",self.page.locator("#example").inner_text())
    def test_navigation_focus(self):
        for stage in ["explore","guided","formative","reflection"]:
            self.page.locator('[data-go="'+stage+'"]').click()
            self.assertTrue(self.page.locator("#"+stage).is_visible())
        self.assertEqual(self.page.evaluate("document.activeElement.id"),"")
        self.assertTrue(self.page.locator("#reflection input").first.evaluate("(e)=>e===document.activeElement"))
    def test_guidance_and_reset(self):
        self.page.locator("#hintButton").click()
        self.assertIn("Tuliskan dulu",self.page.locator("#hintText").inner_text())
        self.page.locator("#guideNote").fill("Saya mengamati perubahan tabel.")
        self.page.locator("#hintButton").click()
        self.assertIn("f(0)",self.page.locator("#hintText").inner_text())
        self.page.locator("#guideNote").fill("Saya memperbaiki catatan.")
        self.assertTrue(self.page.locator("#hintText").is_hidden())
    def test_formative_uses_shared_utility(self):
        self.page.locator("#check").click()
        self.assertIn("Lengkapi bagian dugaan, bukti, revisi",self.page.locator("#feedback").inner_text())
        for id in ["claim","evidence","revision"]:
            self.page.locator("#"+id).fill("Argumen matematika yang perlu diperiksa.")
        self.page.locator("[data-reflect]").first.check()
        self.page.locator("#check").click()
        self.assertIn("1 dari 4",self.page.locator("#feedback").inner_text())
        self.assertIn("bukan skor",self.page.locator("#feedback").inner_text())
    def test_missing_configuration_is_reported(self):
        self.page.route("**/c30-unit-template-config.js",lambda route:route.abort())
        self.page.reload()
        self.assertTrue(self.page.locator("#loadError").is_visible())
    def test_missing_shared_module_is_reported(self):
        self.page.route("**/c28-shared-learning.js",lambda route:route.abort())
        self.page.reload()
        self.assertTrue(self.page.locator("#loadError").is_visible())
    def test_mobile_reflow(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":812})
            self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)
    def test_no_persistence_after_reload(self):
        self.page.locator("#claim").fill("Dugaan lokal")
        self.page.reload()
        self.assertEqual(self.page.locator("#claim").input_value(),"")

if __name__=="__main__":
    unittest.main()

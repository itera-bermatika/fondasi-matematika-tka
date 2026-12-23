"""P03-C27: integration checks for both offline SMA learning laboratories."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

ROOT=pathlib.Path(__file__).resolve().parents[2]/"content/p03"
PAGES={
    "linear":ROOT/"c24-sma-linear-interactive-lab.html",
    "quadratic":ROOT/"c04-sma-quadratic-interactive-lab.html",
}
NAV={
    "linear":[("linearFlowExplore","m"),("linearFlowGuide","linearGuideAnswer"),("linearFlowFormative","linearClaim"),("linearFlowReflect","linearReflectClaim")],
    "quadratic":[("flowExplore","a"),("flowGuide","guideTitle"),("flowFormative","formativeTask"),("flowReflect","rubricClaim")],
}
class IntegratedSmaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
    def setUp(self):
        self.context=self.browser.new_context(viewport={"width":1280,"height":800})
        self.page=self.context.new_page()
        self.errors=[]
        self.page.on("pageerror",lambda error:self.errors.append(str(error)))
    def tearDown(self):
        self.assertEqual(self.errors,[])
        self.context.close()
    def open_unit(self,unit):
        self.page.goto(PAGES[unit].as_uri())
    def test_both_units_have_four_accessible_navigation_targets(self):
        for unit,items in NAV.items():
            with self.subTest(unit=unit):
                self.open_unit(unit)
                for button,target in items:
                    self.page.locator("#"+button).click()
                    self.assertEqual(self.page.evaluate("document.activeElement.id"),target)
    def test_both_units_preserve_notes_during_navigation(self):
        for unit in PAGES:
            with self.subTest(unit=unit):
                self.open_unit(unit)
                guide="linearGuideAnswer" if unit=="linear" else "guideAnswer"
                form="linearClaim" if unit=="linear" else "formativeClaim"
                nav="linearFlowFormative" if unit=="linear" else "flowFormative"
                self.page.locator("#"+guide).fill("Catatan matematis lokal")
                self.page.locator("#"+nav).click()
                self.page.locator("#"+form).fill("Dugaan dapat diuji")
                self.assertEqual(self.page.locator("#"+guide).input_value(),"Catatan matematis lokal")
                self.assertEqual(self.page.locator("#"+form).input_value(),"Dugaan dapat diuji")
    def test_both_units_have_independent_reflection_state(self):
        self.open_unit("linear")
        self.page.locator("#linearReflectClaim").check()
        self.open_unit("quadratic")
        self.assertFalse(self.page.locator("#rubricClaim").is_checked())
        self.page.locator("#rubricClaim").check()
        self.open_unit("linear")
        self.assertFalse(self.page.locator("#linearReflectClaim").is_checked())
    def test_both_units_preserve_topic_specific_math(self):
        self.open_unit("linear")
        self.page.locator("#m").fill("0")
        self.assertEqual(self.page.locator("#rangeTextLinear").inner_text(),"Range: {1}")
        self.open_unit("quadratic")
        self.assertEqual(self.page.locator("#vertexText").inner_text(),"(2, −1)")
        self.assertEqual(self.page.locator("#rangeText").inner_text(),"[−1, ∞)")
    def test_both_units_mobile_reflow(self):
        for unit in PAGES:
            for width in (320,375):
                with self.subTest(unit=unit,width=width):
                    self.page.set_viewport_size({"width":width,"height":812})
                    self.open_unit(unit)
                    self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)
                    button=NAV[unit][-1][0]
                    self.page.locator("#"+button).click()
                    self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)
    def test_no_cross_page_persistence(self):
        self.open_unit("quadratic")
        self.page.locator("#formativeClaim").fill("Dugaan sementara")
        self.open_unit("linear")
        self.page.locator("#linearClaim").fill("Dugaan kedua")
        self.open_unit("quadratic")
        self.assertEqual(self.page.locator("#formativeClaim").input_value(),"")
        self.open_unit("linear")
        self.assertEqual(self.page.locator("#linearClaim").input_value(),"")

if __name__=="__main__":
    unittest.main()

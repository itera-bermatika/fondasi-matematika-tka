"""P03-C28: integration of shared offline formative utility in both labs."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

P03=pathlib.Path(__file__).resolve().parents[2]/"content/p03"
class SharedModuleTests(unittest.TestCase):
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
    def open(self,name):
        self.page.goto((P03/name).as_uri())
    def test_shared_utility_loaded_offline_both_labs(self):
        for name in ["c04-sma-quadratic-interactive-lab.html","c24-sma-linear-interactive-lab.html"]:
            with self.subTest(name=name):
                self.open(name)
                self.assertTrue(self.page.evaluate("typeof FondasiLearning==='object'"))
                self.assertEqual(self.page.evaluate("FondasiLearning.inspect(['a','b','c'],[true,false,false,false],0).checked"),1)
    def test_shared_contract_rejects_invalid_shape(self):
        self.open("c24-sma-linear-interactive-lab.html")
        self.assertTrue(self.page.evaluate("(()=>{try{FondasiLearning.inspect(['a'],[],0);return false}catch(e){return e instanceof TypeError}})()"))
    def test_shared_utility_has_no_score(self):
        self.open("c04-sma-quadratic-interactive-lab.html")
        result=self.page.evaluate("FondasiLearning.inspect(['dugaan','bukti','revisi'],[true,true,true,true],0)")
        self.assertEqual(result["checked"],4)
        self.assertNotIn("score",result)
        self.assertNotIn("correct",result)
    def test_linear_formative_feedback_still_operates(self):
        self.open("c24-sma-linear-interactive-lab.html")
        self.page.locator("#linearFormCheck").click()
        self.assertIn("Lengkapi bagian dugaan, bukti, revisi",self.page.locator("#linearFormFeedback").inner_text())
    def test_quadratic_formative_feedback_still_operates(self):
        self.open("c04-sma-quadratic-interactive-lab.html")
        self.page.locator("#formativeCheck").click()
        self.assertIn("Lengkapi bagian dugaan, bukti, revisi",self.page.locator("#formativeFeedback").inner_text())
    def test_validated_topic_configurations(self):
        for name,unit in [("c04-sma-quadratic-interactive-lab.html","SMA-FK-QUADRATIC-01"),("c24-sma-linear-interactive-lab.html","SMA-FL-LINEAR-01")]:
            with self.subTest(name=name):
                self.open(name)
                self.assertEqual(self.page.locator("html").get_attribute("data-learning-config"),unit)
                self.assertTrue(self.page.locator("#moduleWarning").is_hidden())
                self.assertEqual(self.page.evaluate("FondasiLearning.configure({id:'SMA-TEST-01',topic:'uji',stages:['explore','guided','formative','reflection']}).stages.length"),4)

    def test_invalid_configurations_rejected(self):
        self.open("c24-sma-linear-interactive-lab.html")
        result=self.page.evaluate("""() => {
            const valid={id:'SMA-NEW-01',topic:'fungsi-rasional',stages:['explore','guided','formative','reflection']};
            const c=FondasiLearning.configure(valid);
            valid.stages[0]='broken';
            const checks=[c.stages[0]==='explore',Object.isFrozen(c),Object.isFrozen(c.stages)];
            for(const wrong of [{...valid,id:'bad'},{...valid,stages:['explore']},{...valid,topic:''}]){
                try{FondasiLearning.configure(wrong);checks.push(false)}catch(e){checks.push(e instanceof TypeError)}
            }
            return checks;
        }""")
        self.assertEqual(result,[True]*6)

    def test_missing_shared_module_has_actionable_warning(self):
        for name in ["c04-sma-quadratic-interactive-lab.html","c24-sma-linear-interactive-lab.html"]:
            with self.subTest(name=name):
                self.page.route("**/c28-shared-learning.js",lambda route:route.abort())
                self.open(name)
                self.assertTrue(self.page.locator("#moduleWarning").is_visible())
                self.assertIn("folder assets",self.page.locator("#moduleWarning").inner_text())
                self.assertEqual(self.page.locator("main").get_attribute("aria-disabled"),"true")
                self.page.unroute("**/c28-shared-learning.js")

    def test_empty_state_is_not_shared_reference(self):
        self.open("c04-sma-quadratic-interactive-lab.html")
        self.assertTrue(self.page.evaluate("(()=>{const a=FondasiLearning.empty(),b=FondasiLearning.empty();a.reflection[0]=true;return !b.reflection[0]})()"))

if __name__=="__main__":
    unittest.main()

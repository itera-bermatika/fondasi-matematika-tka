"""P03-C36: integrated learning-unit contract facade tests."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()

class UnitContractTests(unittest.TestCase):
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
  self.page.on('pageerror',lambda e:self.errors.append(str(e)))
  self.page.goto(URL)
 def tearDown(self):
  self.assertEqual(self.errors,[])
  self.page.close()
 def evaluate(self,script):
  return self.page.evaluate(script)
 def test_both_units_pass(self):
  self.assertTrue(self.evaluate("FondasiUnitValidator.validate(FondasiUnitTemplate).ok"))
  self.assertTrue(self.evaluate("FondasiUnitValidator.validate(FondasiQuadraticTemplate).ok"))
 def test_result_is_immutable(self):
  self.assertTrue(self.evaluate("Object.isFrozen(FondasiUnitValidator.validate(FondasiUnitTemplate))"))
 def test_bad_learning_id_is_classified(self):
  self.assertEqual(self.evaluate("FondasiUnitValidator.validate({...FondasiUnitTemplate,id:'bad'}).stage"),'learning-contract')
 def test_bad_presentation_is_classified(self):
  self.assertEqual(self.evaluate("FondasiUnitValidator.validate({...FondasiUnitTemplate,hints:[null]}).stage"),'presentation-contract')
 def test_bad_polynomial_table_is_classified(self):
  self.assertEqual(self.evaluate("FondasiUnitValidator.validate({...FondasiUnitTemplate,example:[[-1,-1],[0,2],[1,3]]}).stage"),'polynomial-table')
 def test_bad_range_is_classified(self):
  self.assertEqual(self.evaluate("FondasiUnitValidator.validate({...FondasiUnitTemplate,range:{kind:'finite',values:[1]}}).stage"),'domain-codomain-range')
 def test_missing_facade_is_visible(self):
  self.page.route('**/c36-unit-validator.js',lambda route:route.abort())
  self.page.reload()
  self.assertTrue(self.page.locator('#loadError').is_visible())
 def test_no_scoring_api(self):
  self.assertEqual(self.evaluate("Object.keys(FondasiUnitValidator)"),['validate'])
 def test_invalid_topic_not_loaded(self):
  self.page.goto(URL+'?unit=unknown')
  self.assertTrue(self.page.locator('#loadError').is_visible())
if __name__=='__main__':
 unittest.main()

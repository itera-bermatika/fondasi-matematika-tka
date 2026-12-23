"""P03-C33: verify configured tables against an independent polynomial oracle."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()
class MathOracleTests(unittest.TestCase):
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
 def test_valid_linear_and_quadratic(self):
  for topic,rows in [('linear',4),('quadratic',6)]:
   with self.subTest(topic=topic):
    self.page.goto(URL+'?unit='+topic)
    self.assertTrue(self.page.locator('#loadError').is_hidden())
    self.assertEqual(self.page.locator('#example tr').count(),rows)
 def test_oracle_detects_single_wrong_value(self):
  self.page.goto(URL)
  result=self.page.evaluate("""() => FondasiMathOracle.validate({model:{kind:'linear',coefficients:[2,1]},example:[[-1,-1],[0,2],[1,3]]})""")
  self.assertFalse(result['ok'])
  self.assertEqual(result['mismatches'],[1])
 def test_quadratic_model_math(self):
  self.page.goto(URL)
  result=self.page.evaluate("""() => FondasiMathOracle.validate({model:{kind:'quadratic',coefficients:[1,-4,3]},example:[[0,3],[1,0],[2,-1],[3,0],[4,3]]})""")
  self.assertTrue(result['ok'])
 def test_reject_invalid_polynomial_shape(self):
  self.page.goto(URL)
  cases=[
   {'model':{'kind':'quadratic','coefficients':[0,2,1]},'example':[[0,1]]},
   {'model':{'kind':'linear','coefficients':[2,float('nan')]},'example':[[0,1]]},
   {'model':{'kind':'linear','coefficients':[2,1,4]},'example':[[0,4]]},
  ]
  for case in cases:
   with self.subTest(case=str(case)):
    self.assertFalse(self.page.evaluate('(u)=>FondasiMathOracle.validate(u).ok',case))
 def test_corrupted_config_blocks_table(self):
  bad="""window.FondasiQuadraticTemplate={id:'SMA-TEMPLATE-QUADRATIC-01',topic:'fungsi-kuadrat',stages:['explore','guided','formative','reflection'],title:'Kuadrat',explore:'Tabel',guide:'Uji',hints:['Petunjuk'],model:{kind:'quadratic',coefficients:[1,-4,3]},example:[[0,3],[1,0],[2,0],[3,0],[4,3]]};"""
  self.page.route('**/c31-quadratic-template-config.js',lambda route:route.fulfill(status=200,content_type='application/javascript',body=bad))
  self.page.goto(URL+'?unit=quadratic')
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.locator('#example tr').count(),0)
 def test_missing_oracle_is_reported(self):
  self.page.route('**/c33-math-oracle.js',lambda route:route.abort())
  self.page.goto(URL)
  self.assertTrue(self.page.locator('#loadError').is_visible())
 def test_no_answer_scoring(self):
  self.page.goto(URL)
  self.assertEqual(self.page.evaluate("Object.keys(FondasiMathOracle)"),['validate'])
  self.assertIn('bukan skor',self.page.locator('main').inner_text())
if __name__=='__main__':
 unittest.main()

"""P03-C34: set-theoretic validation for configured polynomial learning units."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()
class SetOracleTests(unittest.TestCase):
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
 def check(self,unit):
  return self.page.evaluate('(u)=>FondasiSetOracle.validate(u)',unit)
 def test_both_configurations_pass(self):
  for topic in ('linear','quadratic'):
   self.page.goto(URL+'?unit='+topic)
   self.assertTrue(self.page.locator('#loadError').is_hidden())
   self.assertTrue(self.page.evaluate("FondasiSetOracle.validate(window.FondasiUnitTemplate).ok" if topic=='linear' else "FondasiSetOracle.validate(window.FondasiQuadraticTemplate).ok"))
 def test_wrong_range_rejected(self):
  self.assertEqual(self.page.evaluate("""() => {const u={...FondasiUnitTemplate,range:{kind:'finite',values:[-1,1,4]}};return FondasiSetOracle.validate(u).reason}"""),'incorrect-finite-range')
 def test_codomain_must_contain_outputs(self):
  self.assertEqual(self.page.evaluate("""() => {const u={...FondasiUnitTemplate,codomain:{kind:'finite',values:[-1,1]}};return FondasiSetOracle.validate(u).reason}"""),'codomain-excludes-output')
 def test_domain_must_be_unique(self):
  self.assertEqual(self.page.evaluate("""() => {const u={...FondasiUnitTemplate,domain:{kind:'finite',values:[-1,0,0]}};return FondasiSetOracle.validate(u).reason}"""),'invalid-finite-domain')
 def test_table_must_cover_declared_domain(self):
  self.assertEqual(self.page.evaluate("""() => {const u={...FondasiUnitTemplate,example:[[-1,-1],[0,1]]};return FondasiSetOracle.validate(u).reason}"""),'table-does-not-cover-domain')
 def test_real_quadratic_range(self):
  result=self.page.evaluate("""() => FondasiSetOracle.validate({model:{kind:'quadratic',coefficients:[1,-4,3]},domain:{kind:'real'},codomain:{kind:'real'},range:{kind:'interval',boundary:'lower',value:-1,inclusive:true}})""")
  self.assertTrue(result['ok'])
 def test_wrong_real_quadratic_bound(self):
  result=self.page.evaluate("""() => FondasiSetOracle.validate({model:{kind:'quadratic',coefficients:[-1,4,-3]},domain:{kind:'real'},codomain:{kind:'real'},range:{kind:'interval',boundary:'lower',value:1,inclusive:true}})""")
  self.assertEqual(result['reason'],'incorrect-quadratic-range')
 def test_real_linear_constant_range(self):
  valid=self.page.evaluate("""() => FondasiSetOracle.validate({model:{kind:'linear',coefficients:[0,5]},domain:{kind:'real'},codomain:{kind:'real'},range:{kind:'finite',values:[5]}}).ok""")
  self.assertTrue(valid)
 def test_invalid_config_blocks_rendering(self):
  bad="""window.FondasiQuadraticTemplate={id:'SMA-TEMPLATE-QUADRATIC-01',topic:'fungsi-kuadrat',stages:['explore','guided','formative','reflection'],title:'Kuadrat',explore:'Tabel',guide:'Uji',hints:['Petunjuk'],model:{kind:'quadratic',coefficients:[1,-4,3]},domain:{kind:'finite',values:[0,1,2,3,4]},codomain:{kind:'real'},range:{kind:'finite',values:[-1,0,4]},example:[[0,3],[1,0],[2,-1],[3,0],[4,3]]};"""
  self.page.route('**/c31-quadratic-template-config.js',lambda route:route.fulfill(status=200,content_type='application/javascript',body=bad))
  self.page.goto(URL+'?unit=quadratic')
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.locator('#example tr').count(),0)
if __name__=='__main__':
 unittest.main()

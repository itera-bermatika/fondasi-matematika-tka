"""P03-C47 parameter controls and mathematical invariants."""
import pathlib,unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c47-rational-parameter-preview.html").as_uri()
class Parameters(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True)
 @classmethod
 def tearDownClass(cls):
  cls.browser.close();cls.pw.stop()
 def setUp(self):
  self.page=self.browser.new_page();self.errors=[]
  self.page.on('pageerror',lambda e:self.errors.append(str(e)))
 def tearDown(self):
  self.assertEqual(self.errors,[]);self.page.close()
 def visit(self,topic='rational'):
  self.page.goto(URL+'?unit='+topic);self.assertTrue(self.page.locator('#loadError').is_hidden())
 def change(self,key,value):
  self.page.locator('#rationalParam'+key).evaluate("(e,v)=>{e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}))}",value)
 def test_initial_state(self):
  self.visit();self.assertIn('a tidak boleh nol' if False else 'Domain: semua real kecuali 1',self.page.locator('#rationalParameterStatus').inner_text())
 def test_a_changes_curve_but_not_asymptotes(self):
  self.visit();self.change('a',-2);s=self.page.locator('#rationalParameterStatus').inner_text()
  self.assertIn('x=1',s);self.assertIn('y=3',s);self.assertEqual(self.page.locator('#rationalGraph svg path').count(),2)
 def test_h_moves_domain_exclusion(self):
  self.visit();self.change('h',-2);self.assertIn('Domain: semua real kecuali -2',self.page.locator('#rationalParameterStatus').inner_text())
 def test_k_moves_range_exclusion(self):
  self.visit();self.change('k',-1);self.assertIn('Range: semua real kecuali -1',self.page.locator('#rationalParameterStatus').inner_text())
 def test_zero_a_is_rejected(self):
  self.visit();self.change('a',0);self.assertEqual(self.page.locator('#rationalParama').input_value(),'2')
 def test_undefined_table_row_tracks_h(self):
  self.visit();self.change('h',-2);self.assertIn('-2\ttidak terdefinisi',self.page.locator('#rationalGraphTable').inner_text())
 def test_baseline_table_remains_labeled(self):
  self.visit();self.change('h',-2);self.assertIn('fungsi awal',self.page.locator('#rationalDomainNote').inner_text())
 def test_reset_restores_defaults(self):
  self.visit();self.change('a',-2);self.change('h',-2);self.change('k',-1)
  self.page.locator('#rationalParameterReset').click()
  self.assertIn('Domain: semua real kecuali 1',self.page.locator('#rationalParameterStatus').inner_text())
  self.assertIn('Range: semua real kecuali 3',self.page.locator('#rationalParameterStatus').inner_text())
 def test_other_topics_unchanged(self):
  for topic in ('linear','quadratic'):
   self.visit(topic);self.assertEqual(self.page.locator('#rationalParameterPanel').count(),0)
 def test_mobile_reflow(self):
  self.page.set_viewport_size({'width':320,'height':700});self.visit()
  self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),320)
if __name__=='__main__':unittest.main()

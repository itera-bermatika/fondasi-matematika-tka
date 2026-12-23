"""P03-C45: guided rational learning interactions in isolated preview."""
import pathlib,unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c45-rational-guided-preview.html").as_uri()
class GuidedRational(unittest.TestCase):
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
  self.page.goto(URL+'?unit='+topic)
  self.assertTrue(self.page.locator('#loadError').is_hidden())
 def test_four_guided_steps(self):
  self.visit()
  self.assertEqual(self.page.locator('#rationalGuidedSteps [role=group] button').count(),4)
 def test_first_step_domain(self):
  self.visit();self.assertIn('penyebut',self.page.locator('#rationalStepPrompt').inner_text())
 def test_range_step(self):
  self.visit();self.page.get_by_role('button',name='2. Tabel dan range diskret').click()
  self.assertIn('kodomain',self.page.locator('#rationalStepPrompt').inner_text())
 def test_real_range_reasoning(self):
  self.visit();self.page.get_by_role('button',name='3. Range pada domain real').click()
  self.assertIn('f(x)=3',self.page.locator('#rationalStepPrompt').inner_text())
 def test_asymptote_step(self):
  self.visit();self.page.get_by_role('button',name='4. Asimtot dan representasi').click()
  self.assertIn('asimtot',self.page.locator('#rationalStepPrompt').inner_text().lower())
 def test_hint_is_step_specific_and_resets(self):
  self.visit();self.page.locator('#rationalStepHintButton').click()
  self.assertIn('x−1=0',self.page.locator('#rationalStepHint').inner_text())
  self.page.get_by_role('button',name='3. Range pada domain real').click()
  self.assertTrue(self.page.locator('#rationalStepHint').is_hidden())
  self.page.locator('#rationalStepHintButton').click()
  self.assertIn('2/(x−1)',self.page.locator('#rationalStepHint').inner_text())
 def test_selected_step_semantics(self):
  self.visit();self.page.get_by_role('button',name='2. Tabel dan range diskret').click()
  self.assertEqual(self.page.locator('#rationalGuidedSteps [aria-pressed=true]').count(),1)
 def test_polynomial_topics_unaffected(self):
  for topic in ('linear','quadratic'):
   with self.subTest(topic=topic):
    self.visit(topic)
    self.assertEqual(self.page.locator('#rationalGuidedSteps').count(),0)
 def test_missing_guidance_fails_closed(self):
  self.page.route('**/c45-rational-guided-steps.js',lambda route:route.abort())
  self.page.goto(URL+'?unit=rational')
  self.assertTrue(self.page.locator('#loadError').is_visible())
 def test_mobile_no_overflow(self):
  self.page.set_viewport_size({'width':320,'height':700});self.visit()
  self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),320)
if __name__=='__main__':unittest.main()

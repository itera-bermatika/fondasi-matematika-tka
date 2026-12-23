"""P03-C37: browser stability audit for consolidated template validation."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()
class StabilityTests(unittest.TestCase):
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
 def tearDown(self):
  self.assertEqual(self.errors,[])
  self.page.close()
 def test_both_units_render_without_errors(self):
  for topic in ('linear','quadratic'):
   with self.subTest(topic=topic):
    self.page.goto(URL+'?unit='+topic)
    self.assertTrue(self.page.locator('#loadError').is_hidden())
    self.assertEqual(self.page.locator('section').count(),4)
    self.assertTrue(self.page.locator('html').get_attribute('data-unit-id'))
 def test_invalid_topic_focuses_error(self):
  self.page.goto(URL+'?unit=not-supported')
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.evaluate('document.activeElement.id'),'loadError')
 def test_missing_dependency_focuses_error(self):
  self.page.route('**/c33-math-oracle.js',lambda route:route.abort())
  self.page.goto(URL)
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.evaluate('document.activeElement.id'),'loadError')
 def test_unexpected_validator_exception_is_handled(self):
  self.page.route('**/c36-unit-validator.js',lambda route:route.fulfill(status=200,content_type='application/javascript',body="window.FondasiUnitValidator={validate(){throw Error('injected test failure')}};"))
  self.page.goto(URL)
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.evaluate('document.activeElement.id'),'loadError')
 def test_topic_switching_does_not_leak_answers(self):
  self.page.goto(URL+'?unit=linear')
  self.page.locator('#claim').fill('Pernyataan linear')
  self.page.get_by_role('link',name='Contoh fungsi kuadrat').click()
  self.assertEqual(self.page.locator('#claim').input_value(),'')
  self.page.locator('#claim').fill('Pernyataan kuadrat')
  self.page.get_by_role('link',name='Contoh fungsi linear').click()
  self.assertEqual(self.page.locator('#claim').input_value(),'')
 def test_formative_and_guidance_both_topics(self):
  for topic in ('linear','quadratic'):
   with self.subTest(topic=topic):
    self.page.goto(URL+'?unit='+topic)
    self.page.locator('#guideNote').fill('Pengamatan sementara')
    self.page.locator('#hintButton').click()
    self.assertTrue(self.page.locator('#hintText').is_visible())
    self.page.locator('#check').click()
    self.assertIn('Lengkapi bagian',self.page.locator('#feedback').inner_text())
 def test_mobile_reflow_both_topics(self):
  for topic in ('linear','quadratic'):
   for width in (320,375,768):
    with self.subTest(topic=topic,width=width):
     self.page.set_viewport_size({'width':width,'height':800})
     self.page.goto(URL+'?unit='+topic)
     self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),width)
 def test_no_remote_requests(self):
  remote=[]
  self.page.on('request',lambda req:remote.append(req.url) if req.url.startswith(('http://','https://')) else None)
  self.page.goto(URL+'?unit=quadratic')
  self.assertEqual(remote,[])
if __name__=='__main__':
 unittest.main()

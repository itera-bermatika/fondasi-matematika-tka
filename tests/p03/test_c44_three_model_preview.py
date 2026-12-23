"""P03-C44: isolated browser preview for linear, quadratic and rational functions."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c44-three-model-internal-preview.html").as_uri()

class ThreeModelPreview(unittest.TestCase):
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
 def visit(self,topic):
  self.page.goto(URL+'?unit='+topic)
  self.assertTrue(self.page.locator('#loadError').is_hidden())
 def test_three_models_load(self):
  for topic in ('linear','quadratic','rational'):
   with self.subTest(topic=topic):
    self.visit(topic)
    self.assertEqual(self.page.locator('section').count(),4)
    self.assertEqual(self.page.locator('#example table tr').count(),4 if topic=='linear' else 6 if topic=='quadratic' else 5)
 def test_rational_values_and_excluded_point(self):
  self.visit('rational')
  self.assertIn('x=1 tidak terdefinisi',self.page.locator('#rationalDomainNote').inner_text())
  self.assertEqual(self.page.locator('#example table tr').all_inner_texts()[1:],['-1\t2','0\t1','2\t5','3\t4'])
 def test_rational_guided_hint(self):
  self.visit('rational')
  self.page.locator('#guideNote').fill('Penyebut tidak boleh nol.')
  self.page.locator('#hintButton').click()
  self.assertIn('penyebut',self.page.locator('#hintText').inner_text().lower())
 def test_navigation_does_not_retain_input(self):
  self.visit('rational')
  self.page.locator('#claim').fill('Jawaban sementara')
  self.page.get_by_role('link',name='Contoh fungsi linear').click()
  self.assertEqual(self.page.locator('#claim').input_value(),'')
 def test_invalid_topic_focuses_alert(self):
  self.page.goto(URL+'?unit=unsupported')
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.evaluate('document.activeElement.id'),'loadError')
 def test_rational_oracle_missing_blocks_render(self):
  self.page.route('**/c42-rational-prototype-oracle.js',lambda route:route.abort())
  self.page.goto(URL+'?unit=rational')
  self.assertTrue(self.page.locator('#loadError').is_visible())
  self.assertEqual(self.page.locator('#example table').count(),0)
 def test_rational_invalid_config_blocks_render(self):
  self.page.route('**/c43-rational-prototype-config.js',lambda route:route.fulfill(status=200,content_type='application/javascript',body="""window.FondasiRationalPrototype={id:'SMA-TEMPLATE-RATIONAL-01',topic:'fungsi-rasional',stages:['explore','guided','formative','reflection'],title:'Bad',explore:'Bad',guide:'Bad',hints:['Bad'],model:{kind:'shifted-reciprocal',a:2,h:1,k:3},domain:{kind:'finite',values:[-1,0,1,3]},codomain:{kind:'real'},range:{kind:'finite',values:[1,2,4,5]},example:[[-1,2],[0,1],[1,0],[3,4]]};"""))
  self.page.goto(URL+'?unit=rational')
  self.assertTrue(self.page.locator('#loadError').is_visible())
 def test_reflow_three_models(self):
  for topic in ('linear','quadratic','rational'):
   for width in (320,375,768):
    with self.subTest(topic=topic,width=width):
     self.page.set_viewport_size({'width':width,'height':800})
     self.visit(topic)
     self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),width)
 def test_no_remote_requests(self):
  remote=[]
  self.page.on('request',lambda req:remote.append(req.url) if req.url.startswith(('http://','https://')) else None)
  self.visit('rational')
  self.assertEqual(remote,[])
if __name__=='__main__':
 unittest.main()

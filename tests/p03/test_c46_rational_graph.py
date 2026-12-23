"""P03-C46 interactive rational graph browser regressions."""
import pathlib,unittest
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c46-rational-visualization-preview.html").as_uri()
class RationalGraph(unittest.TestCase):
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
 def test_graph_has_semantic_title_description(self):
  self.visit();self.assertEqual(self.page.locator('#rationalGraph svg[role=img] title').count(),1)
  self.assertEqual(self.page.locator('#rationalGraph svg desc').count(),1)
 def test_two_curve_branches(self):
  self.visit();self.assertEqual(self.page.locator('#rationalGraph svg path').count(),2)
 def test_asymptotes_are_drawn(self):
  self.visit();self.assertGreaterEqual(self.page.locator('#rationalGraph svg line[stroke-dasharray]').count(),2)
 def test_undefined_point_is_not_a_function_value(self):
  self.visit();self.assertIn('tidak terdefinisi',self.page.locator('#rationalGraphTable').inner_text())
 def test_table_is_mathematically_correct(self):
  self.visit();self.assertEqual(self.page.locator('#rationalGraphTable tr').all_inner_texts()[1:],['-1\t2','0\t1','1\ttidak terdefinisi','2\t5','3\t4'])
 def test_domain_and_range_are_explicit(self):
  self.visit();s=self.page.locator('#rationalGraphSummary').inner_text()
  self.assertIn('kecuali 1',s);self.assertIn('kecuali 3',s)
 def test_viewport_change_preserves_mathematical_domain(self):
  self.visit();before=self.page.locator('#rationalGraphSummary').inner_text()
  self.page.locator('#rationalViewport').evaluate("e=>{e.value='10';e.dispatchEvent(new Event('input',{bubbles:true}))}")
  self.assertEqual(self.page.locator('#rationalGraphSummary').inner_text(),before)
 def test_other_topics_do_not_render_graph(self):
  for topic in ('linear','quadratic'):
   self.visit(topic);self.assertEqual(self.page.locator('#rationalGraph').count(),0)
 def test_missing_graph_module_fails_closed(self):
  self.page.route('**/c46-rational-graph.js',lambda route:route.abort())
  self.page.goto(URL+'?unit=rational');self.assertTrue(self.page.locator('#loadError').is_visible())
 def test_small_screen_reflow(self):
  self.page.set_viewport_size({'width':320,'height':700});self.visit()
  self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth'),320)
if __name__=='__main__':unittest.main()

"""P03-C62 keyboard focus, viewport continuity and accessible slider value tests."""
import pathlib, unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c47-rational-parameter-preview.html").as_uri()+"?unit=rational"

class AccessibleRationalControls(unittest.TestCase):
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
  self.page.goto(URL)
  self.assertTrue(self.page.locator("#loadError").is_hidden())
 def tearDown(self):
  self.page.close()
 def change(self,key,value):
  self.page.locator("#rationalParam"+key).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
 def test_viewport_value_and_focus_survive_parameter_change(self):
  viewport=self.page.locator("#rationalViewport")
  viewport.evaluate("(el)=>{el.value=String(9);el.dispatchEvent(new Event('input',{bubbles:true}))}")
  viewport.focus()
  self.change("h",2)
  self.assertEqual(self.page.locator("#rationalViewport").input_value(),"9")
  self.assertEqual(self.page.evaluate("document.activeElement.id"),"rationalViewport")
  self.assertIn("[-7, 11]",self.page.locator("#rationalViewportValue").inner_text())
 def test_keyboard_viewport_remains_operable_after_parameter_change(self):
  self.page.locator("#rationalViewport").focus()
  self.change("k",-1)
  before=float(self.page.locator("#rationalViewport").input_value())
  self.page.keyboard.press("ArrowRight")
  self.assertEqual(float(self.page.locator("#rationalViewport").input_value()),before+1)
 def test_all_parameter_sliders_have_named_values(self):
  for key in ("a","h","k"):
   slider=self.page.locator("#rationalParam"+key)
   self.assertEqual(slider.get_attribute("aria-describedby"),"rationalParamValue"+key)
   self.assertTrue(self.page.locator("label[for=rationalParam"+key+"]").count())
   self.assertEqual(self.page.locator("#rationalParamValue"+key).inner_text(),slider.input_value())
  self.assertEqual(self.page.locator("#rationalViewport").get_attribute("aria-describedby"),"rationalViewportValue")
 def test_reset_restores_parameter_values_without_losing_viewport_setting(self):
  self.page.locator("#rationalViewport").evaluate("(el)=>{el.value=String(10);el.dispatchEvent(new Event('input',{bubbles:true}))}")
  self.change("h",-2)
  self.page.locator("#rationalParameterReset").click()
  self.assertEqual(self.page.locator("#rationalParamh").input_value(),"1")
  self.assertEqual(self.page.locator("#rationalViewport").input_value(),"10")

if __name__=="__main__":
 unittest.main()

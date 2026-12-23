"""P03-C51 browser integration for C48 inquiry and C49 consistency."""
import pathlib, unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c47-rational-parameter-preview.html").as_uri()

class RationalInquiryIntegration(unittest.TestCase):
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
  self.page.on("pageerror",lambda e:self.errors.append(str(e)))
 def tearDown(self):
  self.assertEqual(self.errors,[])
  self.page.close()
 def visit(self,unit="rational"):
  self.page.goto(URL+"?unit="+unit)
  self.assertTrue(self.page.locator("#loadError").is_hidden())
 def change(self,key,value):
  self.page.locator("#rationalParam"+key).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
 def test_three_inquiry_options_and_initial_state(self):
  self.visit()
  self.assertEqual(self.page.locator("#rationalInquiryPanel [aria-pressed]").count(),3)
  self.assertEqual(self.page.locator("#rationalInquiryPanel [aria-pressed=true]").count(),1)
  self.assertIn("Parameter a",self.page.locator("#rationalInquiryPanel").inner_text())
 def test_hint_requires_observation(self):
  self.visit()
  self.page.locator("#rationalInquiryHint").click()
  self.assertIn("pengamatan awal",self.page.locator("#rationalInquiryFeedback").inner_text())
  self.page.locator("#rationalInquiryAnswer").fill("Saya melihat kedua cabang berubah posisi.")
  self.page.locator("#rationalInquiryHint").click()
  self.assertIn("Bandingkan dua keadaan",self.page.locator("#rationalInquiryFeedback").inner_text())
 def test_switch_clears_prior_answer_and_feedback(self):
  self.visit()
  self.page.locator("#rationalInquiryAnswer").fill("Dugaan awal saya mengenai parameter a.")
  self.page.locator("#rationalInquiryCheck").click()
  self.page.get_by_role("button",name="Parameter h").click()
  self.assertEqual(self.page.locator("#rationalInquiryAnswer").input_value(),"")
  self.assertEqual(self.page.locator("#rationalInquiryFeedback").inner_text(),"")
  self.assertIn("penyebut",self.page.locator("#rationalInquiryPrompt").inner_text())
 def test_no_automatic_correctness_claim(self):
  self.visit()
  self.page.locator("#rationalInquiryAnswer").fill("Pernyataan ini sengaja salah tetapi panjang sekali.")
  self.page.locator("#rationalInquiryCheck").click()
  self.assertIn("bukan bukti kebenaran matematis",self.page.locator("#rationalInquiryFeedback").inner_text())
 def test_one_parameter_change_and_table(self):
  self.visit()
  self.change("h",-2)
  self.assertIn("Satu parameter berubah: h",self.page.locator("#rationalConsistencyStatus").inner_text())
  rows=self.page.locator("#rationalConsistencyTable tbody tr")
  self.assertEqual(rows.count(),7)
  self.assertEqual(rows.nth(3).locator("td").all_inner_texts(),["1","-2"])
  self.assertEqual(rows.nth(4).locator("td").all_inner_texts(),["3","3"])
 def test_multiple_changes_and_capture(self):
  self.visit()
  self.change("h",-2)
  self.change("k",-1)
  self.assertIn("Lebih dari satu parameter",self.page.locator("#rationalConsistencyStatus").inner_text())
  self.page.locator("#rationalCaptureBaseline").click()
  self.assertIn("Belum ada perubahan",self.page.locator("#rationalConsistencyStatus").inner_text())
  self.change("a",-2)
  self.assertIn("Satu parameter berubah: a",self.page.locator("#rationalConsistencyStatus").inner_text())
 def test_reset_refreshes_comparison(self):
  self.visit()
  self.change("h",-2)
  self.page.locator("#rationalParameterReset").click()
  self.assertIn("Belum ada perubahan",self.page.locator("#rationalConsistencyStatus").inner_text())
  self.assertIn("Domain: semua real kecuali 1",self.page.locator("#rationalParameterStatus").inner_text())
 def test_reject_zero_without_false_comparison(self):
  self.visit()
  self.change("a",0)
  self.assertEqual(self.page.locator("#rationalParama").input_value(),"2")
  self.assertIn("Belum ada perubahan",self.page.locator("#rationalConsistencyStatus").inner_text())
 def test_other_units_are_isolated(self):
  for unit in ("linear","quadratic"):
   self.visit(unit)
   self.assertEqual(self.page.locator("#rationalInquiryPanel").count(),0)
   self.assertEqual(self.page.locator("#rationalConsistencyPanel").count(),0)
 def test_mobile_reflow(self):
  self.page.set_viewport_size({"width":320,"height":700})
  self.visit()
  self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),320)
 def test_keyboard_navigation(self):
  self.visit()
  button=self.page.locator("#rationalCaptureBaseline")
  button.focus()
  self.assertTrue(button.evaluate("(e)=>document.activeElement===e"))
  self.page.keyboard.press("Enter")
  self.assertIn("Belum ada perubahan",self.page.locator("#rationalConsistencyStatus").inner_text())

if __name__=="__main__":
 unittest.main()

"""P03-C57 regression checks: mathematical invariants, inquiry state and accessibility semantics.
Requires playwright and installed Chromium; no API or external network.
"""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c47-rational-parameter-preview.html").as_uri()+"?unit=rational"

class RationalRegression(unittest.TestCase):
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
  self.page.goto(URL)
  self.assertTrue(self.page.locator("#loadError").is_hidden())
 def tearDown(self):
  try:
   self.assertEqual(self.errors,[])
  finally:
   self.page.close()
 def change(self,key,value):
  self.page.locator("#rationalParam"+key).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
 def test_hint_does_not_advance_without_observation(self):
  self.page.locator("#rationalInquiryHint").click()
  self.page.locator("#rationalInquiryHint").click()
  self.page.locator("#rationalInquiryAnswer").fill("Saya mengamati posisi cabang sebelum dan sesudah perubahan.")
  self.page.locator("#rationalInquiryHint").click()
  self.assertIn("Bandingkan dua keadaan",self.page.locator("#rationalInquiryFeedback").inner_text())
  self.page.locator("#rationalInquiryHint").click()
  self.assertIn("Amati tanda",self.page.locator("#rationalInquiryFeedback").inner_text())
 def test_switch_resets_hint_sequence(self):
  self.page.locator("#rationalInquiryAnswer").fill("Saya membandingkan kedua cabang dengan teliti.")
  self.page.locator("#rationalInquiryHint").click()
  self.page.get_by_role("button",name="Parameter k").click()
  self.page.locator("#rationalInquiryAnswer").fill("Saya membandingkan pergeseran vertikal.")
  self.page.locator("#rationalInquiryHint").click()
  self.assertIn("Bandingkan dua keadaan",self.page.locator("#rationalInquiryFeedback").inner_text())
 def test_h_changes_domain_not_range(self):
  self.change("h",-2)
  self.assertIn("Domain: semua real kecuali -2",self.page.locator("#rationalParameterStatus").inner_text())
  self.assertIn("Range: semua real kecuali 3",self.page.locator("#rationalParameterStatus").inner_text())
 def test_k_changes_range_not_domain(self):
  self.change("k",-1)
  self.assertIn("Domain: semua real kecuali 1",self.page.locator("#rationalParameterStatus").inner_text())
  self.assertIn("Range: semua real kecuali -1",self.page.locator("#rationalParameterStatus").inner_text())
 def test_sign_of_a_does_not_move_asymptotes(self):
  self.change("a",-2)
  self.assertIn("Asimtot tegak x=1",self.page.locator("#rationalParameterStatus").inner_text())
  self.assertIn("asimtot datar y=3",self.page.locator("#rationalParameterStatus").inner_text())
  self.assertIn("Satu parameter berubah: a",self.page.locator("#rationalConsistencyStatus").inner_text())
 def test_inquiry_accessible_control_semantics(self):
  self.assertEqual(self.page.locator("#rationalInquiryPanel [role=group][aria-label='Pilih investigasi']").count(),1)
  self.assertEqual(self.page.locator("label[for=rationalInquiryAnswer]").count(),1)
  self.assertEqual(self.page.locator("#rationalInquiryPanel button[type=button]").count(),5)
  self.assertEqual(self.page.locator("#rationalInquiryPanel [aria-pressed=true]").count(),1)
  self.assertEqual(self.page.locator("#rationalInquiryFeedback[role=status]").count(),1)
 def test_baseline_capture_is_keyboard_operable(self):
  self.change("h",-2)
  self.page.locator("#rationalCaptureBaseline").focus()
  self.page.keyboard.press("Enter")
  self.assertIn("Belum ada perubahan",self.page.locator("#rationalConsistencyStatus").inner_text())

if __name__=="__main__":
 unittest.main()

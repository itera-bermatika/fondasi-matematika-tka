"""P03-C58 cross-model isolation and shared guided-hint regressions."""
import pathlib, unittest
from playwright.sync_api import sync_playwright

BASE=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c47-rational-parameter-preview.html").as_uri()

class CrossModelAudit(unittest.TestCase):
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
  try:
   self.assertEqual(self.errors,[])
  finally:
   self.page.close()
 def visit(self,unit):
  self.page.goto(BASE+"?unit="+unit)
  self.assertTrue(self.page.locator("#loadError").is_hidden())
 def test_each_unit_has_own_valid_title_and_id(self):
  seen=[]
  for unit in ("linear","quadratic","rational"):
   self.visit(unit)
   seen.append(self.page.locator("html").get_attribute("data-unit-id"))
   self.assertTrue(self.page.locator("#unitTitle").inner_text().strip())
   self.assertGreater(self.page.locator("#example table").count(),0)
  self.assertEqual(len(set(seen)),3)
 def test_rational_controls_never_mount_on_polynomial_units(self):
  for unit in ("linear","quadratic"):
   self.visit(unit)
   for selector in ("#rationalGraph","#rationalParameterPanel","#rationalInquiryPanel","#rationalConsistencyPanel","#rationalGuidedSteps"):
    self.assertEqual(self.page.locator(selector).count(),0,unit+" "+selector)
 def test_shared_hint_empty_click_does_not_consume_first_hint(self):
  for unit in ("linear","quadratic","rational"):
   self.visit(unit)
   self.page.locator("#hintButton").click()
   self.page.locator("#hintButton").click()
   self.assertIn("Tuliskan dulu",self.page.locator("#hintText").inner_text())
   self.page.locator("#guideNote").fill("Saya mengamati perubahan nilai fungsi dan menguji dugaan.")
   self.page.locator("#hintButton").click()
   first=self.page.locator("#hintText").inner_text()
   expected=self.page.evaluate("() => ({linear:window.FondasiUnitTemplate,quadratic:window.FondasiQuadraticTemplate,rational:window.FondasiRationalPrototype})[new URLSearchParams(location.search).get('unit')].hints[0]")
   self.assertEqual(first,expected)
 def test_switching_units_does_not_carry_form_answers(self):
  self.visit("rational")
  self.page.locator("#claim").fill("Dugaan yang perlu diperiksa")
  self.page.locator("#guideNote").fill("Pengamatan sementara")
  self.visit("linear")
  self.assertEqual(self.page.locator("#claim").input_value(),"")
  self.assertEqual(self.page.locator("#guideNote").input_value(),"")
 def test_formative_feedback_does_not_grade_correctness(self):
  for unit in ("linear","quadratic","rational"):
   self.visit(unit)
   for field in ("claim","evidence","revision"):
    self.page.locator("#"+field).fill("Teks panjang yang belum tentu benar secara matematis")
   self.page.locator("#check").click()
   message=self.page.locator("#feedback").inner_text()
   self.assertIn("Periksa sendiri",message)
   self.assertIn("bukan skor",message)

if __name__=="__main__":
 unittest.main()

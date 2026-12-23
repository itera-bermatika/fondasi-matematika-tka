"""P03-C05 browser validation. Run with python -m unittest tests/p03/test_c05_quadratic_browser.py after installing playwright and Chromium."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL = (pathlib.Path(__file__).resolve().parents[2] / "content/p03/c04-sma-quadratic-interactive-lab.html").as_uri()


class QuadraticBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(headless=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def setUp(self):
        self.page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.goto(URL)

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.page.close()

    def test_default_function(self):
        self.assertEqual(self.page.locator("#symText").inner_text(), "x = 2")
        self.assertEqual(self.page.locator("#vertexText").inner_text(), "(2, −1)")
        self.assertEqual(self.page.locator("#rangeText").inner_text(), "[−1, ∞)")
        self.assertEqual(self.page.locator("#codomainText").inner_text(), "ℝ")
        self.assertEqual(self.page.locator("#values td:nth-child(2)").all_inner_texts(), ["3", "0", "−1", "0", "3"])
        self.assertTrue(self.page.locator("#curve").get_attribute("d").startswith("M"))

    def test_downward_parabola(self):
        for selector, value in [("#a", "-1"), ("#b", "4"), ("#c", "-3")]:
            self.page.locator(selector).evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}", value)
        self.assertEqual(self.page.locator("#vertexText").inner_text(), "(2, 1)")
        self.assertEqual(self.page.locator("#rangeText").inner_text(), "(−∞, 1]")
        self.assertIn("Ke bawah", self.page.locator("#openingText").inner_text())

    def test_discrete_domain_is_not_curve(self):
        self.page.locator("#domain").select_option("sample")
        self.assertEqual(self.page.locator("#rangeText").inner_text(), "{−1, 0, 3}")
        self.assertEqual(self.page.locator("#curve").get_attribute("d"), "")
        self.assertEqual(self.page.locator("#samples circle").count(), 5)
        self.assertEqual(self.page.locator("#codomainText").inner_text(), "ℝ")

    def test_discrete_extrema_not_confused_with_continuous_vertex(self):
        self.page.locator("#a").evaluate("(el)=>{el.value='1';el.dispatchEvent(new Event('input',{bubbles:true}))}")
        self.page.locator("#b").evaluate("(el)=>{el.value='-5';el.dispatchEvent(new Event('input',{bubbles:true}))}")
        self.page.locator("#c").evaluate("(el)=>{el.value='3';el.dispatchEvent(new Event('input',{bubbles:true}))}")
        self.page.locator("#domain").select_option("sample")
        self.assertIn("perpanjangan pada ℝ", self.page.locator("#vertexText").inner_text())
        self.assertIn("minimum = −3", self.page.locator("#openingText").inner_text())
        self.assertIn("maksimum = 3", self.page.locator("#openingText").inner_text())
        self.assertEqual(self.page.locator("#rangeText").inner_text(), "{−3, −1, 3}")

    def test_zero_a_is_rejected(self):
        self.page.locator("#a").evaluate("(el)=>{el.value='0';el.dispatchEvent(new Event('input',{bubbles:true}))}")
        self.assertNotEqual(self.page.locator("#a").input_value(), "0")
        self.assertEqual(self.page.locator("#vertexText").inner_text(), "(2, −1)")

    def test_reset_and_keyboard(self):
        self.page.locator("#b").fill("2")
        self.page.locator("#reset").click()
        self.assertEqual(self.page.locator("#b").input_value(), "-4")
        self.assertEqual(self.page.locator("#domain").input_value(), "real")
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "a")

    def test_guided_steps_and_hints(self):
        self.assertIn("Langkah 1 dari 3", self.page.locator("#guideProgress").inner_text())
        self.assertTrue(self.page.locator("#guideHintText").is_hidden())
        self.page.locator("#guideHint").click()
        self.assertTrue(self.page.locator("#guideHintText").is_visible())
        self.assertEqual(self.page.locator("#guideHint").get_attribute("aria-expanded"), "true")
        self.page.locator("#guideNext").click()
        self.assertIn("Langkah 2 dari 3", self.page.locator("#guideProgress").inner_text())
        self.assertTrue(self.page.locator("#guideHintText").is_hidden())
        self.page.locator("#guideNext").click()
        self.assertTrue(self.page.locator("#guideNext").is_disabled())
        self.page.locator("#guidePrev").click()
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "guideTitle")

    def test_guided_notes_transient_and_per_step(self):
        self.page.locator("#guideAnswer").fill("Dugaan saya: bentuk grafik berubah.")
        self.page.locator("#guideNext").click()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(), "")
        self.page.locator("#guideAnswer").fill("Saya mengamati sumbu simetri.")
        self.page.locator("#guidePrev").click()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(), "Dugaan saya: bentuk grafik berubah.")
        self.page.reload()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(), "")
        self.assertEqual(self.page.locator("#guideProgress").inner_text(), "Langkah 1 dari 3")

    def test_keyboard_navigation_and_hint_accessibility(self):
        self.page.locator("#guideHint").focus()
        self.page.keyboard.press("Enter")
        self.assertTrue(self.page.locator("#guideHintText").is_visible())
        self.assertEqual(self.page.locator("#guideHint").get_attribute("aria-expanded"), "true")
        self.page.keyboard.press("Enter")
        self.assertTrue(self.page.locator("#guideHintText").is_hidden())
        self.page.locator("#guideNext").focus()
        self.page.keyboard.press("Enter")
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "guideTitle")
        self.assertEqual(self.page.locator("#guideProgress").inner_text(), "Langkah 2 dari 3")
        self.assertEqual(self.page.locator("#guideStatus").get_attribute("role"), "status")
        self.assertEqual(self.page.locator("#a").get_attribute("aria-describedby"), "aHelp")

    def test_zoom_200_percent_and_narrow_viewport(self):
        self.page.set_viewport_size({"width": 320, "height": 700})
        self.page.evaluate("document.body.style.zoom='2'")
        self.assertTrue(self.page.locator("#guideAnswer").is_visible())
        self.assertTrue(self.page.locator("#guideHint").is_visible())
        self.assertTrue(self.page.locator("#guideNext").is_visible())
        self.assertTrue(self.page.locator("#plot").is_visible())

    def test_adaptive_feedback_empty_and_partial(self):
        self.page.locator("#guideCheck").click()
        self.assertIn("Tuliskan dulu", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideAnswer").fill("Arah buka atas dan bawah tampak berbeda, dan saya menyebut minimum serta maksimum.")
        self.assertTrue(self.page.locator("#guideFeedback").is_hidden())
        self.page.locator("#guideCheck").click()
        self.assertIn("bukan verifikasi jawaban", self.page.locator("#guideFeedback").inner_text())
        self.assertNotIn("Jawaban benar", self.page.locator("#guideFeedback").inner_text())

    def test_feedback_per_step_and_no_persistence(self):
        self.page.locator("#guideAnswer").fill("Saya melihat perubahan sumbu dan arah buka pada grafik.")
        self.page.locator("#guideCheck").click()
        first = self.page.locator("#guideFeedback").inner_text()
        self.page.locator("#guideNext").click()
        self.assertTrue(self.page.locator("#guideFeedback").is_hidden())
        self.page.locator("#guideAnswer").fill("Saya mengubah nilai b dan membandingkan dua sumbu simetri.")
        self.page.locator("#guideCheck").click()
        self.assertIn("x = −b/(2a)", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guidePrev").click()
        self.assertEqual(self.page.locator("#guideFeedback").inner_text(), first)
        self.page.reload()
        self.assertTrue(self.page.locator("#guideFeedback").is_hidden())
        self.assertEqual(self.page.locator("#guideAnswer").input_value(), "")

    def test_misconception_positive_a_downward_not_praised(self):
        self.page.locator("#guideAnswer").fill("Ketika a positif, parabola membuka ke bawah dan puncak maksimum.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Periksa kembali hubungan tanda a", self.page.locator("#guideFeedback").inner_text())
        self.assertNotIn("Kamu menyebut arah buka", self.page.locator("#guideFeedback").inner_text())

    def test_negation_does_not_trigger_keyword_praise(self):
        self.page.locator("#guideAnswer").fill("Saya tidak yakin apakah puncak minimum atau maksimum ketika arah buka ke atas.")
        self.page.locator("#guideCheck").click()
        self.assertIn("keraguan", self.page.locator("#guideFeedback").inner_text())

    def test_domain_range_equivalence_misconception(self):
        self.page.locator("#guideNext").click()
        self.page.locator("#guideNext").click()
        self.page.locator("#guideAnswer").fill("Range selalu sama dengan kodomain untuk setiap domain diskret.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Periksa kembali apakah kodomain dan range", self.page.locator("#guideFeedback").inner_text())

    def test_letter_b_inside_other_word_not_evidence(self):
        self.page.locator("#guideNext").click()
        self.page.locator("#guideAnswer").fill("Saya mencoba mengamati sumbu dan sebab lain yang mungkin terjadi.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Tuliskan dua nilai b", self.page.locator("#guideFeedback").inner_text())

    def test_diagnostic_levels_incomplete_and_misconception(self):
        self.page.locator("#guideCheck").click()
        self.assertIn("belum cukup", self.page.locator("#guideDiagnosis").inner_text())
        self.page.locator("#guideAnswer").fill("Ketika a positif, parabola membuka ke bawah dan puncak maksimum.")
        self.page.locator("#guideCheck").click()
        self.assertIn("indikasi miskonsepsi", self.page.locator("#guideDiagnosis").inner_text())
        self.assertIn("Tahap bantuan 1", self.page.locator("#guideDiagnosis").inner_text())
        self.page.locator("#guideCheck").click()
        self.assertIn("Tahap bantuan 2", self.page.locator("#guideDiagnosis").inner_text())
        self.assertIn("Gunakan a=1 dan a=−1", self.page.locator("#guideFeedback").inner_text())

    def test_diagnostic_clarification_and_reset_on_edit(self):
        self.page.locator("#guideAnswer").fill("Saya tidak yakin apakah puncak minimum ketika a positif.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Perlu klarifikasi", self.page.locator("#guideDiagnosis").inner_text())
        self.page.locator("#guideAnswer").fill("Saat a positif grafik membuka ke atas dan puncak minimum.")
        self.assertTrue(self.page.locator("#guideDiagnosis").is_hidden())
        self.page.locator("#guideCheck").click()
        self.assertIn("Tahap bantuan 1", self.page.locator("#guideDiagnosis").inner_text())
        self.assertIn("belum dinilai", self.page.locator("#guideDiagnosis").inner_text())

    def test_diagnostic_state_separate_by_step_and_reload(self):
        self.page.locator("#guideAnswer").fill("Ketika a positif, parabola membuka ke bawah dan puncak maksimum.")
        self.page.locator("#guideCheck").click()
        self.page.locator("#guideNext").click()
        self.assertTrue(self.page.locator("#guideDiagnosis").is_hidden())
        self.page.locator("#guidePrev").click()
        self.assertIn("indikasi miskonsepsi", self.page.locator("#guideDiagnosis").inner_text())
        self.page.reload()
        self.assertTrue(self.page.locator("#guideDiagnosis").is_hidden())

    def test_remedial_incomplete_and_clarification_paths(self):
        self.page.locator("#guideCheck").click()
        self.assertIn("Mulai dengan menuliskan parameter", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideCheck").click()
        self.assertIn("Buat dua baris pengamatan", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideAnswer").fill("Saya tidak yakin apakah nilai minimum berpindah saat a berubah.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Pilih satu dugaan", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideCheck").click()
        self.assertIn("Pisahkan kalimat", self.page.locator("#guideFeedback").inner_text())

    def test_remedial_range_misconception_path(self):
        self.page.locator("#guideNext").click()
        self.page.locator("#guideNext").click()
        self.page.locator("#guideAnswer").fill("Range selalu sama dengan kodomain untuk semua fungsi.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Bandingkan dugaanmu", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideCheck").click()
        self.assertIn("domain {0,1,2}", self.page.locator("#guideFeedback").inner_text())

    def test_remedial_unverified_b_axis_path(self):
        self.page.locator("#guideNext").click()
        self.page.locator("#guideAnswer").fill("Saya mengamati perubahan grafik ketika satu parameter digeser.")
        self.page.locator("#guideCheck").click()
        self.assertIn("Tambahkan bukti numerik", self.page.locator("#guideFeedback").inner_text())
        self.page.locator("#guideCheck").click()
        self.assertIn("Pertahankan a=1", self.page.locator("#guideFeedback").inner_text())

    def test_formative_requires_claim_evidence_revision(self):
        self.page.locator("#formativeCheck").click()
        self.assertIn("dugaan, bukti, revisi", self.page.locator("#formativeFeedback").inner_text())
        self.page.locator("#formativeClaim").fill("Jika a positif, titik puncak adalah minimum pada domain real.")
        self.page.locator("#formativeCheck").click()
        self.assertIn("bukti, revisi", self.page.locator("#formativeFeedback").inner_text())
        self.page.locator("#formativeEvidence").fill("Pada a=1, b=0, c=0, nilai f(0)=0 dan f(1)=1.")
        self.page.locator("#formativeRevision").fill("Dugaan dipertahankan setelah dibandingkan dengan a negatif.")
        self.page.locator("#formativeCheck").click()
        self.assertIn("belum memverifikasi kebenaran", self.page.locator("#formativeFeedback").inner_text())

    def test_formative_task_isolation_and_clear(self):
        self.page.locator("#formativeClaim").fill("Dugaan untuk koefisien a")
        self.page.locator("#formativeTask").select_option("2")
        self.assertEqual(self.page.locator("#formativeClaim").input_value(), "")
        self.assertIn("kodomain", self.page.locator("#formativePrompt").inner_text())
        self.page.locator("#formativeClaim").fill("Dugaan khusus domain diskret")
        self.page.locator("#formativeTask").select_option("0")
        self.assertEqual(self.page.locator("#formativeClaim").input_value(), "Dugaan untuk koefisien a")
        self.page.locator("#formativeClear").click()
        self.assertEqual(self.page.locator("#formativeClaim").input_value(), "")
        self.page.locator("#formativeTask").select_option("2")
        self.assertEqual(self.page.locator("#formativeClaim").input_value(), "Dugaan khusus domain diskret")

    def test_formative_edit_invalidates_feedback_and_reload_clears(self):
        self.page.locator("#formativeCheck").click()
        self.assertFalse(self.page.locator("#formativeFeedback").is_hidden())
        self.page.locator("#formativeClaim").fill("Dugaan baru untuk diuji")
        self.assertTrue(self.page.locator("#formativeFeedback").is_hidden())
        self.page.reload()
        self.assertEqual(self.page.locator("#formativeClaim").input_value(), "")
        self.assertTrue(self.page.locator("#formativeFeedback").is_hidden())

    def test_formative_rubric_reflection_not_scoring(self):
        self.page.locator("#formativeCheck").click()
        self.assertIn("4 indikator refleksi", self.page.locator("#formativeFeedback").inner_text())
        for selector in ["#rubricClaim", "#rubricEvidence", "#rubricLogic", "#rubricRevision"]:
            self.page.locator(selector).check()
        self.page.locator("#formativeCheck").click()
        self.assertIn("bukan bukti jawaban benar", self.page.locator("#formativeFeedback").inner_text())
        self.assertNotIn("Lulus", self.page.locator("#formativeFeedback").inner_text())

    def test_formative_rubric_isolated_and_reset(self):
        self.page.locator("#rubricClaim").check()
        self.page.locator("#formativeTask").select_option("1")
        self.assertFalse(self.page.locator("#rubricClaim").is_checked())
        self.page.locator("#rubricEvidence").check()
        self.page.locator("#formativeTask").select_option("0")
        self.assertTrue(self.page.locator("#rubricClaim").is_checked())
        self.assertFalse(self.page.locator("#rubricEvidence").is_checked())
        self.page.locator("#formativeClear").click()
        self.assertFalse(self.page.locator("#rubricClaim").is_checked())
        self.page.locator("#formativeTask").select_option("1")
        self.assertTrue(self.page.locator("#rubricEvidence").is_checked())
        self.page.reload()
        self.assertFalse(self.page.locator("#rubricEvidence").is_checked())

    def test_integrated_learning_navigation_and_focus(self):
        self.page.locator("#flowGuide").click()
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "guideTitle")
        self.page.locator("#flowFormative").click()
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "formativeTask")
        self.page.locator("#flowReflect").click()
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "rubricClaim")
        self.page.locator("#flowExplore").click()
        self.assertEqual(self.page.evaluate("document.activeElement.id"), "a")

    def test_integrated_progress_is_not_score(self):
        self.assertIn("0 dari 3 langkah", self.page.locator("#learningProgress").inner_text())
        self.page.locator("#guideAnswer").fill("Saya mencoba dua nilai a dan mengamati grafik.")
        self.assertIn("1 dari 3 langkah", self.page.locator("#learningProgress").inner_text())
        self.page.locator("#formativeClaim").fill("Saya menduga a positif membuka ke atas.")
        self.page.locator("#rubricClaim").check()
        progress=self.page.locator("#learningProgress").inner_text()
        self.assertIn("1 dari 3 bagian",progress)
        self.assertIn("1 dari 4 indikator",progress)
        self.assertIn("bukan skor",progress)
        self.page.reload()
        self.assertIn("0 dari 3 langkah", self.page.locator("#learningProgress").inner_text())

    def test_integrated_progress_tracks_selected_task_only(self):
        self.page.locator("#formativeClaim").fill("Dugaan awal untuk tugas pertama.")
        self.page.locator("#rubricClaim").check()
        self.assertIn("tugas formatif 1: 1 dari 3",self.page.locator("#learningProgress").inner_text())
        self.page.locator("#formativeTask").select_option("2")
        progress=self.page.locator("#learningProgress").inner_text()
        self.assertIn("tugas formatif 3: 0 dari 3",progress)
        self.assertIn("0 dari 4 indikator",progress)
        self.page.locator("#formativeTask").select_option("0")
        self.assertIn("tugas formatif 1: 1 dari 3",self.page.locator("#learningProgress").inner_text())
        self.assertTrue(self.page.locator("#rubricClaim").is_checked())

    def test_learning_navigation_preserves_notes(self):
        self.page.locator("#guideAnswer").fill("Pengamatan saat tanda a berubah.")
        self.page.locator("#flowFormative").click()
        self.page.locator("#formativeEvidence").fill("Bukti dari grafik dan tabel.")
        self.page.locator("#flowGuide").click()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(),"Pengamatan saat tanda a berubah.")
        self.page.locator("#flowFormative").click()
        self.assertEqual(self.page.locator("#formativeEvidence").input_value(),"Bukti dari grafik dan tabel.")

    def test_learning_flow_mobile_reflow_320_and_375(self):
        for width in [320,375]:
            self.page.set_viewport_size({"width":width,"height":812})
            self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)
            self.page.locator("#flowReflect").click()
            self.assertEqual(self.page.evaluate("document.activeElement.id"),"rubricClaim")
            self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),width)

    def test_consolidated_learning_unit_registry(self):
        registry=self.page.evaluate("({id:document.documentElement.dataset.learningUnit,level:document.documentElement.dataset.learningLevel,topic:document.documentElement.dataset.learningTopic,count:Number(document.documentElement.dataset.learningSteps),formative:Number(document.documentElement.dataset.formativeSteps)})")
        self.assertEqual(registry,{"id":"SMA-FK-QUADRATIC-01","level":"SMA","topic":"fungsi-kuadrat","count":3,"formative":3})
        self.assertIn("1 dari 3",self.page.locator("#guideProgress").inner_text())

    def test_consolidated_state_per_unit(self):
        self.page.locator("#guideAnswer").fill("Catatan pertama dari pengamatan.")
        self.page.locator("#guideNext").click()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(),"")
        self.page.locator("#guidePrev").click()
        self.assertEqual(self.page.locator("#guideAnswer").input_value(),"Catatan pertama dari pengamatan.")

    def test_mobile_no_horizontal_overflow(self):
        self.page.set_viewport_size({"width": 375, "height": 812})
        self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"), 375)
        self.assertTrue(self.page.locator("#plot").is_visible())


if __name__ == "__main__":
    unittest.main()

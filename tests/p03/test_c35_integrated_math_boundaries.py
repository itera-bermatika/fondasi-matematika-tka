"""P03-C35: numerical and set-theoretic boundary regressions for both polynomial oracles."""
import pathlib
import unittest
from playwright.sync_api import sync_playwright

URL=(pathlib.Path(__file__).resolve().parents[2]/"content/p03/c30-sma-multi-topic-template.html").as_uri()

class BoundaryTests(unittest.TestCase):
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
    def tearDown(self):
        self.assertEqual(self.errors,[])
        self.page.close()
    def evaluate(self,script):
        return self.page.evaluate(script)
    def test_distinct_nearby_domain_values_are_not_duplicates(self):
        result=self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[1,0]},
            domain:{kind:'finite',values:[0,1e-10]},
            codomain:{kind:'real'},
            range:{kind:'finite',values:[0,1e-10]},
            example:[[0,0],[1e-10,1e-10]]
        })""")
        self.assertTrue(result["ok"])
        self.assertEqual(len(result["computedRange"]),2)
    def test_exact_duplicate_domain_rejected(self):
        self.assertEqual(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[1,0]},
            domain:{kind:'finite',values:[0,0]},codomain:{kind:'real'},
            range:{kind:'finite',values:[0]},example:[[0,0],[0,0]]
        }).reason"""),"invalid-finite-domain")
    def test_decimal_rounding_does_not_false_reject_codomain(self):
        self.assertTrue(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[1,0.2]},
            domain:{kind:'finite',values:[0.1]},
            codomain:{kind:'finite',values:[0.3]},
            range:{kind:'finite',values:[0.3]},
            example:[[0.1,0.3]]
        }).ok"""))
    def test_downward_quadratic_real_interval(self):
        self.assertTrue(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'quadratic',coefficients:[-1,4,-3]},
            domain:{kind:'real'},codomain:{kind:'real'},
            range:{kind:'interval',boundary:'upper',value:1,inclusive:true}
        }).ok"""))
    def test_open_vertex_interval_rejected(self):
        self.assertEqual(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'quadratic',coefficients:[1,-4,3]},
            domain:{kind:'real'},codomain:{kind:'real'},
            range:{kind:'interval',boundary:'lower',value:-1,inclusive:false}
        }).reason"""),"incorrect-quadratic-range")
    def test_nonzero_linear_real_range(self):
        self.assertTrue(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[-2,5]},
            domain:{kind:'real'},codomain:{kind:'real'},range:{kind:'real'}
        }).ok"""))
    def test_constant_linear_cannot_claim_real_range(self):
        self.assertEqual(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[0,5]},
            domain:{kind:'real'},codomain:{kind:'real'},range:{kind:'real'}
        }).reason"""),"incorrect-constant-range")
    def test_nonfinite_polynomial_output_rejected(self):
        self.assertEqual(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'quadratic',coefficients:[1e308,1,1]},
            domain:{kind:'finite',values:[1e308]},
            codomain:{kind:'real'},range:{kind:'finite',values:[0]},
            example:[[1e308,0]]
        }).reason"""),"nonfinite-output")
    def test_wrong_table_value_fails_both_oracles(self):
        self.assertFalse(self.evaluate("""() => {
            const u={...FondasiQuadraticTemplate,example:[[0,3],[1,0],[2,0],[3,0],[4,3]]};
            return FondasiMathOracle.validate(u).ok||FondasiSetOracle.validate(u).ok;
        }"""))
    def test_finite_codomain_may_properly_contain_range(self):
        self.assertTrue(self.evaluate("""() => FondasiSetOracle.validate({
            model:{kind:'linear',coefficients:[1,0]},
            domain:{kind:'finite',values:[0,1]},
            codomain:{kind:'finite',values:[0,1,2]},
            range:{kind:'finite',values:[0,1]},
            example:[[0,0],[1,1]]
        }).ok"""))
if __name__=="__main__":
    unittest.main()

"""Static checks for operator-assisted P03-A2C-2B-R1 pilot."""
import ast
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "p03_a2c2b_r1_capture.py"

class TestPilotScript(unittest.TestCase):
    def test_valid_python_and_expected_safeguards(self):
        source = SCRIPT.read_text(encoding="utf-8")
        ast.parse(source, filename=str(SCRIPT))
        self.assertIn("headless=False", source)
        self.assertIn("input(", source)
        self.assertIn("screenshot(", source)
        self.assertIn("screenshot_sha256", source)
        self.assertNotIn("storage_state(", source)
        self.assertNotIn("ignore_https_errors=True", source)

if __name__ == "__main__":
    unittest.main()

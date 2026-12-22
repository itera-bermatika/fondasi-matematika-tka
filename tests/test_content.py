#!/usr/bin/env python3
"""P02-A regression tests: valid demo and invalid fixtures."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_content import validate  # noqa: E402

SCHEMA = json.loads((ROOT / "content/schema/unit.schema.json").read_text(encoding="utf-8"))
DEMO = json.loads((ROOT / "content/examples/demo-fractions.json").read_text(encoding="utf-8"))


class ContentTests(unittest.TestCase):
    def test_demo_valid(self):
        self.assertEqual(validate(DEMO, SCHEMA), [])

    def test_required_field(self):
        unit = copy.deepcopy(DEMO)
        del unit["title"]
        self.assertTrue(validate(unit, SCHEMA))

    def test_unknown_field(self):
        unit = copy.deepcopy(DEMO)
        unit["surprise"] = "invalid"
        self.assertTrue(validate(unit, SCHEMA))

    def test_invalid_level(self):
        unit = copy.deepcopy(DEMO)
        unit["level"] = "TK"
        self.assertTrue(validate(unit, SCHEMA))

    def test_empty_objective(self):
        unit = copy.deepcopy(DEMO)
        unit["objectives"] = []
        self.assertTrue(validate(unit, SCHEMA))

    def test_nested_missing_steps(self):
        unit = copy.deepcopy(DEMO)
        del unit["worked_examples"][0]["steps"]
        self.assertTrue(validate(unit, SCHEMA))

    def test_published_without_reviews(self):
        unit = copy.deepcopy(DEMO)
        unit["status"] = "published"
        self.assertTrue(validate(unit, SCHEMA))

    def test_reviewed_without_reviewer(self):
        unit = copy.deepcopy(DEMO)
        unit["status"] = "math-reviewed"
        self.assertTrue(validate(unit, SCHEMA))

    def test_reject_boolean_as_string(self):
        unit = copy.deepcopy(DEMO)
        unit["title"] = True
        self.assertTrue(validate(unit, SCHEMA))


if __name__ == "__main__":
    unittest.main()

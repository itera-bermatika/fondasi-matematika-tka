#!/usr/bin/env python3
"""R8F48 validator regression tests, synthetic rows only."""
import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).with_name("validate_r8f47_pilot_evidence.py")
spec = importlib.util.spec_from_file_location("pilot_validator", MODULE)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class PilotEvidenceGate(unittest.TestCase):
    def test_real_register(self):
        self.assertEqual(validator.validate(), [])

    def check_synthetic(self, mutate):
        with validator.FILE.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        mutate(rows)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "register.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=validator.HEADER)
                writer.writeheader()
                writer.writerows(rows)
            return validator.validate(path)

    def test_no_fabricated_pass(self):
        self.assertTrue(self.check_synthetic(lambda rows: rows[0].update(status="PASS")))

    def test_no_premature_go(self):
        self.assertTrue(self.check_synthetic(lambda rows: rows[0].update(gate_decision="GO")))

    def test_no_duplicate_id(self):
        self.assertTrue(self.check_synthetic(lambda rows: rows[1].update(record_id=rows[0]["record_id"])))

    def test_no_email(self):
        self.assertTrue(self.check_synthetic(lambda rows: rows[0].update(description="test@example.org")))

    def test_no_fake_observation_without_evidence(self):
        def mutate(rows):
            item = dict(rows[0])
            item.update(record_type="OBSERVATION", record_id="OBS-TEST-01", observation_id="OBS-SD-01", status="PASS")
            rows.append(item)
        self.assertTrue(self.check_synthetic(mutate))

if __name__ == "__main__":
    unittest.main()

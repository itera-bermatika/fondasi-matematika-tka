"""Validate P03-C11 independent review register without fabricating reviewer outcomes."""
import csv
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGISTER = ROOT / "content/p03/c11-sma-academic-review-register.csv"
IDS = {f"AR-{i:02d}" for i in range(1, 11)}
SEVERITY = {"NOT_ASSESSED", "NONE", "LOW", "MEDIUM", "HIGH", "CRITICAL"}
DECISIONS = {"NOT_REVIEWED", "REVISION_REQUIRED", "PASS_WITH_NOTES", "PASS", "NOT_APPLICABLE"}


def validate(rows):
    errors = []
    ids = [r["review_id"] for r in rows]
    if len(rows) != 10 or set(ids) != IDS or len(ids) != len(set(ids)):
        errors.append("Expected exactly ten unique AR-01..AR-10 criteria")
    for row in rows:
        ident = row["review_id"]
        if row["severity"] not in SEVERITY:
            errors.append(f"{ident}: invalid severity")
        if row["decision"] not in DECISIONS:
            errors.append(f"{ident}: invalid decision")
        if row["decision"] != "NOT_REVIEWED":
            required = ("reviewer_id", "reviewer_role", "review_date", "evidence_reference", "finding")
            if any(not row[k].strip() for k in required):
                errors.append(f"{ident}: assessed decision lacks reviewer/date/evidence/finding")
        if row["decision"] in {"PASS", "PASS_WITH_NOTES"}:
            if not row["verification_reference"].strip() or not row["verified_by"].strip() or not row["verified_date"].strip():
                errors.append(f"{ident}: positive decision lacks independent verification")
        if row["severity"] in {"HIGH", "CRITICAL"} and row["decision"] in {"PASS", "PASS_WITH_NOTES"}:
            if not row["remediation_reference"].strip():
                errors.append(f"{ident}: high-severity finding not linked to remediation")
    return errors


class AcademicReviewRegisterTests(unittest.TestCase):
    def setUp(self):
        with REGISTER.open(encoding="utf-8", newline="") as file:
            self.rows = list(csv.DictReader(file))

    def test_register_structure(self):
        self.assertEqual(validate(self.rows), [])

    def test_no_unearned_review_signoff(self):
        self.assertTrue(all(row["decision"] == "NOT_REVIEWED" for row in self.rows))
        self.assertTrue(all(not row["reviewer_id"] for row in self.rows))

    def test_fabricated_positive_decision_is_rejected(self):
        row = dict(self.rows[0], decision="PASS")
        altered = [row, *self.rows[1:]]
        self.assertTrue(any("lacks reviewer" in err for err in validate(altered)))

    def test_unremediated_critical_finding_is_rejected(self):
        row = dict(self.rows[0], reviewer_id="external-1", reviewer_role="independent",
                   review_date="2026-12-23", evidence_reference="review-note-1",
                   finding="critical issue", severity="CRITICAL", decision="PASS",
                   verification_reference="review-note-2", verified_by="external-2",
                   verified_date="2026-12-23")
        self.assertTrue(any("not linked to remediation" in err for err in validate([row, *self.rows[1:]])))


if __name__ == "__main__":
    unittest.main()

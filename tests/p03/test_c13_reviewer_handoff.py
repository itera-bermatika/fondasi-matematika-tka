"""P03-C13: guard against invented reviewer assignment and invalid handoff states."""
import csv
import pathlib
import re
import unittest

TRACKER = pathlib.Path(__file__).resolve().parents[2] / "content/p03/c13-sma-reviewer-handoff-tracker.csv"
ACCEPT = {"NOT_REQUESTED", "INVITED", "ACCEPTED", "DECLINED"}
REVIEW = {"NOT_STARTED", "IN_PROGRESS", "SUBMITTED", "CLOSED"}
TRIAGE = {"NOT_STARTED", "IN_PROGRESS", "COMPLETED"}


def errors(rows):
    issues = []
    if len(rows) != 1 or rows[0]["handoff_id"] != "SMA-FK-REVIEW-01":
        issues.append("expected one SMA reviewer handoff row")
    for row in rows:
        if row["acceptance_status"] not in ACCEPT or row["review_status"] not in REVIEW or row["triage_status"] not in TRIAGE:
            issues.append("invalid status")
        if row["acceptance_status"] != "NOT_REQUESTED":
            if not row["reviewer_id"] or not row["invitation_date"] or row["independence_check"] != "CLEARED":
                issues.append("invitation lacks reviewer, date or independence clearance")
        if row["acceptance_status"] == "ACCEPTED" and (not row["acceptance_date"] or not re.fullmatch(r"[0-9a-f]{40}", row["review_commit_sha"])):
            issues.append("acceptance lacks date or pinned commit")
        if row["review_status"] in {"IN_PROGRESS", "SUBMITTED", "CLOSED"} and row["acceptance_status"] != "ACCEPTED":
            issues.append("review cannot begin before acceptance")
        if row["review_status"] in {"SUBMITTED", "CLOSED"} and (not row["submission_date"] or not row["submission_reference"]):
            issues.append("submission lacks date and evidence")
        if row["review_status"] == "CLOSED" and row["triage_status"] != "COMPLETED":
            issues.append("closure requires completed triage")
    return issues


class ReviewerHandoffTests(unittest.TestCase):
    def setUp(self):
        with TRACKER.open(encoding="utf-8", newline="") as f:
            self.rows = list(csv.DictReader(f))

    def test_initial_tracker_valid(self):
        self.assertEqual(errors(self.rows), [])

    def test_no_reviewer_assigned(self):
        self.assertEqual(self.rows[0]["acceptance_status"], "NOT_REQUESTED")
        self.assertEqual(self.rows[0]["review_status"], "NOT_STARTED")
        self.assertFalse(self.rows[0]["reviewer_id"])

    def test_invalid_acceptance_rejected(self):
        changed = dict(self.rows[0], acceptance_status="ACCEPTED")
        self.assertTrue(errors([changed]))

    def test_premature_submission_rejected(self):
        changed = dict(self.rows[0], review_status="SUBMITTED")
        self.assertTrue(errors([changed]))


if __name__ == "__main__":
    unittest.main()

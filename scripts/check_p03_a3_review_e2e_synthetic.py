#!/usr/bin/env python3
"""R7E synthetic E2E state-machine test; no real submissions, identities or approvals."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parents[1] / "content/p03/a3-r7d-secure-review-intake-and-decision-design.json").read_text(encoding="utf-8"))
RULES = {(x["from"], x["to"]): x for x in D["transition_rules"]}

def transition(state, target, actor, evidence):
    rule = RULES.get((state, target))
    if rule is None or rule["actor"] != actor or any(not evidence.get(k) for k in rule["requires"]):
        raise ValueError("Rejected transition")
    if target == "APPROVED_BY_AUTHORITY":
        if evidence.get("synthetic", True) or evidence.get("approver_identity") == evidence.get("reviewer_identity"):
            raise ValueError("Synthetic or self-approval prohibited")
    return target

def denied(*args):
    try:
        transition(*args)
    except ValueError:
        return True
    return False

def main():
    assert D["freeze"] == "DO_NOT_FREEZE"
    intake = dict(submission_id="TEST-001", record_id="sd-s01", kind="NORMATIVE",
                  submission_timestamp="2026-12-23T00:00:00Z", artifact_digest="synthetic-hash")
    s = transition("NOT_SUBMITTED", "RECEIVED_UNVERIFIED", "intake", intake)
    assert denied(s, "APPROVED_BY_AUTHORITY", "intake", intake)
    s = transition(s, "EVIDENCE_CHECK_PENDING", "validator",
                   dict(schema_valid=True, record_id_in_baseline=True))
    assert denied(s, "IDENTITY_CHECK_PENDING", "evidence_verifier", {"source_checked": True})
    s = transition(s, "IDENTITY_CHECK_PENDING", "evidence_verifier",
                   dict(source_checked=True, evidence_verified=True, verification_record="TEST-EVIDENCE"))
    assert denied(s, "READY_FOR_ACADEMIC_DECISION", "validator", {})
    s = transition(s, "READY_FOR_ACADEMIC_DECISION", "authorized_identity_verifier",
                   dict(reviewer_authenticated=True, identity_verification_record="TEST-IDENTITY"))
    approval = dict(explicit_decision="APPROVE", decision_timestamp="2026-12-23T00:00:00Z",
                    approver_identity="TEST-APPROVER", reviewer_identity="TEST-REVIEWER",
                    decision_evidence="TEST-DECISION", separation_of_duties=True, synthetic=True)
    assert denied(s, "APPROVED_BY_AUTHORITY", "authorized_academic_approver", approval)
    assert denied(s, "APPROVED_BY_AUTHORITY", "validator", {**approval, "synthetic": False})
    assert denied(s, "APPROVED_BY_AUTHORITY", "authorized_academic_approver",
                  {**approval, "synthetic": False, "approver_identity": "TEST-REVIEWER"})
    assert denied(s, "APPROVED_BY_AUTHORITY", "authorized_academic_approver",
                  {**approval, "synthetic": False, "decision_evidence": ""})
    assert transition(s, "REVISE_REQUESTED", "authorized_academic_approver",
                      dict(specific_revisions="TEST-REVISION", decision_timestamp="2026-12-23")) == "REVISE_REQUESTED"
    assert transition(s, "REJECTED", "authorized_academic_approver",
                      dict(rejection_reason="TEST-REJECTION", decision_timestamp="2026-12-23")) == "REJECTED"
    assert D["review_counts"]["approved"] == 0
    print("PASS R7E: synthetic intake -> evidence -> identity -> decision, negative approvals rejected; 0 actual approvals")

if __name__ == "__main__":
    main()

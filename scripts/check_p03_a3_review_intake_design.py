#!/usr/bin/env python3
"""R7D: design-contract and negative transition tests. No real reviewer intake."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"
D = json.loads((ROOT / "a3-r7d-secure-review-intake-and-decision-design.json").read_text(encoding="utf-8"))

def can_approve(record):
    required = ("submission_id", "source_verified", "evidence_verified",
                "reviewer_authenticated", "approver_reference", "reviewer_reference",
                "explicit_decision", "decision_evidence", "decision_timestamp")
    return (all(record.get(k) not in (None, "", False) for k in required)
            and record["approver_reference"] != record["reviewer_reference"]
            and record["explicit_decision"] == "APPROVE"
            and not record.get("synthetic", False))

def main():
    transitions = D["transition_rules"]
    assert len(D["states"]) == len(set(D["states"]))
    assert all(t["from"] in D["states"] and t["to"] in D["states"] for t in transitions)
    assert len({(t["from"], t["to"]) for t in transitions}) == len(transitions)
    assert all(t["actor"] == "authorized_academic_approver" for t in transitions if t["to"] == "APPROVED_BY_AUTHORITY")
    assert D["freeze"] == "DO_NOT_FREEZE"
    assert D["review_counts"]["approved"] == 0
    complete = dict(submission_id="SYNTHETIC", source_verified=True, evidence_verified=True,
                    reviewer_authenticated=True, approver_reference="approver",
                    reviewer_reference="reviewer", explicit_decision="APPROVE",
                    decision_evidence="dummy", decision_timestamp="2026-12-23", synthetic=True)
    assert not can_approve({})
    assert not can_approve({"submission_id": "test", "explicit_decision": "APPROVE"})
    assert not can_approve(complete)
    assert not can_approve({**complete, "synthetic": False, "approver_reference": "reviewer"})
    assert not can_approve({**complete, "synthetic": False, "source_verified": False})
    assert not can_approve({**complete, "synthetic": False, "reviewer_authenticated": False})
    print("PASS R7D: transition contract, separation of duties, 6 negative cases, DO_NOT_FREEZE")

if __name__ == "__main__":
    main()

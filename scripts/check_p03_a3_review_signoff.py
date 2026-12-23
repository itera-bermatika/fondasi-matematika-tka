#!/usr/bin/env python3
"""R6Y: fail-closed packet integrity and synthetic negative signoff tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"
FAKE_SIGNATURES = {"TEST_ONLY", "SIMULATED_NOT_VALID", "SIMULATED", "PLACEHOLDER"}
NORM_FIELDS = ("reviewer_identity", "review_date", "evidence_reference",
               "official_competency_text", "official_limitations_text_or_explicit_none",
               "scope_coverage", "decision", "signoff")
EDGE_FIELDS = ("reviewer_identity", "review_date", "decision",
               "mathematical_justification", "learning_objective_specificity",
               "universal_necessity", "signoff")

def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def complete(record, required, decisions):
    return (all(record.get(k) not in (None, "", [], {}) for k in required)
            and record.get("decision") in decisions
            and record.get("signoff") not in FAKE_SIGNATURES
            and not record.get("synthetic", False))

def test_negative_cases():
    cases = [
        ({}, NORM_FIELDS, ("APPROVE", "REVISE", "REJECT")),
        ({"reviewer_identity": "TEST", "decision": "APPROVE"}, NORM_FIELDS, ("APPROVE", "REVISE", "REJECT")),
        ({**dict.fromkeys(NORM_FIELDS, "example"), "decision": "APPROVE", "signoff": "TEST_ONLY"}, NORM_FIELDS, ("APPROVE", "REVISE", "REJECT")),
        ({**dict.fromkeys(NORM_FIELDS, "example"), "decision": "APPROVE", "synthetic": True}, NORM_FIELDS, ("APPROVE", "REVISE", "REJECT")),
        ({**dict.fromkeys(NORM_FIELDS, "example"), "decision": "INVALID"}, NORM_FIELDS, ("APPROVE", "REVISE", "REJECT")),
        ({**dict.fromkeys(EDGE_FIELDS, "example"), "decision": "KEEP_AS_OPTIONAL_SUPPORT", "signoff": "SIMULATED"}, EDGE_FIELDS, ("KEEP_AS_OPTIONAL_SUPPORT", "KEEP_AS_OPTIONAL_CONCEPTUAL_BRIDGE", "REMOVE_GLOBAL_EDGE", "REVISE_RELATION")),
    ]
    assert all(not complete(*case) for case in cases), "Unsafe synthetic approval accepted"
    return len(cases)

def main():
    u = load("a3-r6u-independent-academic-review-packet.json")
    w = load("a3-r6w-operational-decisions-and-signoff-protocol.json")
    v = load("a3-r6v-internal-academic-screening.json")
    n, e = u["normative_reviews"], u["prerequisite_reviews"]
    nq, ep = w["normative_review_queue"], w["operational_edge_proposals"]
    assert len(n) == len(nq) == len(v["normative_rows"]) == 31
    assert len(e) == len(ep) == len(v["edge_triage"]) == 39
    assert len({x["id"] for x in n}) == 31
    assert len({x["edge_id"] for x in e}) == 39
    assert {x["id"] for x in n} == {x["id"] for x in nq}
    assert {x["edge_id"] for x in e} == {x["edge_id"] for x in ep}
    assert all(x["decision"] is None and x["signoff"] is None for x in nq)
    assert all(x["independent_reviewer_decision"] is None and x["independent_signoff"] is None for x in ep)
    assert all(x["access_blocking"] is False and x["universal_mandatory"] is False for x in ep)
    assert w["gate"]["freeze_decision"] == "DO_NOT_FREEZE"
    assert test_negative_cases() == 6
    print("PASS R6Y: 31 rows, 39 edges, 6 synthetic negative cases; DO_NOT_FREEZE")

if __name__ == "__main__":
    main()

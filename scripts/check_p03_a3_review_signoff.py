#!/usr/bin/env python3
"""P03-A3-R6X: fail-closed review-packet validation; no automatic academic approval."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"

def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def signed(record, fields):
    return all(record.get(k) not in (None, "", [], {}) for k in fields) and record.get("signoff") not in ("SIMULATED_NOT_VALID", "TEST_ONLY")

def main():
    u = load("a3-r6u-independent-academic-review-packet.json")
    w = load("a3-r6w-operational-decisions-and-signoff-protocol.json")
    v = load("a3-r6v-internal-academic-screening.json")
    n = u["normative_reviews"]
    e = u["prerequisite_reviews"]
    nq = w["normative_review_queue"]
    ep = w["operational_edge_proposals"]
    assert len(n) == len(nq) == len(v["normative_rows"]) == 31
    assert len(e) == len(ep) == len(v["edge_triage"]) == 39
    assert len({x["id"] for x in n}) == 31
    assert len({x["edge_id"] for x in e}) == 39
    assert {x["id"] for x in n} == {x["id"] for x in nq}
    assert {x["edge_id"] for x in e} == {x["edge_id"] for x in ep}
    assert all(x["decision"] is None and x["signoff"] is None for x in nq)
    assert all(x["independent_reviewer_decision"] is None and x["independent_signoff"] is None for x in ep)
    assert all(x["access_blocking"] is False and x["universal_mandatory"] is False for x in ep)
    assert not signed({}, ["reviewer_identity", "decision", "evidence_reference", "signoff"])
    assert not signed({"reviewer_identity": "TEST", "decision": "APPROVE", "signoff": "TEST_ONLY"}, ["reviewer_identity", "decision", "evidence_reference", "signoff"])
    assert w["gate"]["freeze_decision"] == "DO_NOT_FREEZE"
    print("PASS P03-A3-R6X: 31 normative rows, 39 edges, unsigned records and synthetic negative tests")

if __name__ == "__main__":
    main()

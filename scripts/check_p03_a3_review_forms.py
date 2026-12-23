#!/usr/bin/env python3
"""R7B: validate R7A review CSVs, including negative import tests (no real approvals)."""
import csv
import io
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "content" / "p03"
NORM = "a3-r7a-normative-review-form.csv"
EDGE = "a3-r7a-prerequisite-review-form.csv"
N_DEC = "decision_APPROVE_REVISE_REJECT"
E_DEC = "decision_KEEP_AS_OPTIONAL_CONCEPTUAL_BRIDGE_KEEP_AS_OPTIONAL_SUPPORT_REMOVE_GLOBAL_EDGE_REVISE_RELATION"
N_ALLOWED = {"APPROVE", "REVISE", "REJECT"}
E_ALLOWED = {"KEEP_AS_OPTIONAL_CONCEPTUAL_BRIDGE", "KEEP_AS_OPTIONAL_SUPPORT", "REMOVE_GLOBAL_EDGE", "REVISE_RELATION"}
SYNTHETIC = {"TEST_ONLY", "SIMULATED", "SIMULATED_NOT_VALID"}
N_REQUIRED = ["official_competency_verbatim", "official_limitations_verbatim_or_NONE", "source_evidence_reference", "scope_complete_YN", "out_of_scope_YN", "reviewer_full_name", "reviewer_affiliation_role", "review_date_ISO", "reviewer_attestation"]
E_REQUIRED = ["universal_necessity_YN", "mathematical_justification", "reviewer_full_name", "reviewer_affiliation_role", "review_date_ISO", "evidence_reference", "reviewer_attestation"]

def read_csv(text):
    stream = io.StringIO(text, newline="")
    reader = csv.DictReader(stream, strict=True)
    assert reader.fieldnames and len(reader.fieldnames) == len(set(reader.fieldnames)), "Invalid/duplicate header"
    rows = list(reader)
    assert all(None not in row and all(k is not None for k in row) for row in rows), "Ragged CSV row"
    return rows

def review_state(row, decision_col, allowed, required):
    decision = row[decision_col].strip()
    if not decision:
        return "PENDING"
    if decision not in allowed:
        return "INVALID"
    if any(not row[k].strip() for k in required):
        return "INVALID"
    if row["reviewer_attestation"].strip().upper() in SYNTHETIC:
        return "INVALID"
    try:
        date.fromisoformat(row["review_date_ISO"].strip())
    except ValueError:
        return "INVALID"
    for key in ("scope_complete_YN", "out_of_scope_YN", "universal_necessity_YN", "access_blocking_requested_YN"):
        if key in row and row[key].strip() and row[key].strip() not in ("Y", "N"):
            return "INVALID"
    if "access_blocking_requested_YN" in row and row["access_blocking_requested_YN"].strip() == "Y":
        return "REQUIRES_SEPARATE_POLICY_REVIEW"
    return "STRUCTURALLY_COMPLETE_NOT_AUTHENTICATED"

def main():
    packet = json.loads((ROOT / "a3-r6u-independent-academic-review-packet.json").read_text(encoding="utf-8"))
    n = read_csv((ROOT / NORM).read_text(encoding="utf-8-sig"))
    e = read_csv((ROOT / EDGE).read_text(encoding="utf-8-sig"))
    assert len(n) == 31 and len(e) == 39
    assert {x["record_id"] for x in n} == {x["id"] for x in packet["normative_reviews"]}
    assert {x["edge_id"] for x in e} == {x["edge_id"] for x in packet["prerequisite_reviews"]}
    assert len({x["record_id"] for x in n}) == 31 and len({x["edge_id"] for x in e}) == 39
    assert all(review_state(x, N_DEC, N_ALLOWED, N_REQUIRED) == "PENDING" for x in n)
    assert all(review_state(x, E_DEC, E_ALLOWED, E_REQUIRED) == "PENDING" for x in e)
    # Negative tests are isolated in-memory and must never be written as real review.
    sample = dict(n[0])
    sample[N_DEC] = "APPROVE"
    assert review_state(sample, N_DEC, N_ALLOWED, N_REQUIRED) == "INVALID"
    sample.update({k: "example" for k in N_REQUIRED})
    sample["review_date_ISO"] = "2026-12-23"
    sample["scope_complete_YN"] = "Y"
    sample["out_of_scope_YN"] = "N"
    sample["reviewer_attestation"] = "TEST_ONLY"
    assert review_state(sample, N_DEC, N_ALLOWED, N_REQUIRED) == "INVALID"
    sample["reviewer_attestation"] = "example"
    assert review_state(sample, N_DEC, N_ALLOWED, N_REQUIRED) == "STRUCTURALLY_COMPLETE_NOT_AUTHENTICATED"
    sample[N_DEC] = "ACCEPTED_AUTOMATICALLY"
    assert review_state(sample, N_DEC, N_ALLOWED, N_REQUIRED) == "INVALID"
    es = dict(e[0])
    es[E_DEC] = "REMOVE_GLOBAL_EDGE"
    assert review_state(es, E_DEC, E_ALLOWED, E_REQUIRED) == "INVALID"
    es.update({k: "example" for k in E_REQUIRED})
    es["review_date_ISO"] = "2026-12-23"
    es["universal_necessity_YN"] = "N"
    es["access_blocking_requested_YN"] = "Y"
    assert review_state(es, E_DEC, E_ALLOWED, E_REQUIRED) == "REQUIRES_SEPARATE_POLICY_REVIEW"
    assert all(not x[N_DEC] for x in n) and all(not x[E_DEC] for x in e)
    print("PASS R7B: 31 normative + 39 prerequisite rows; 6 synthetic import scenarios; 0 approvals; DO_NOT_FREEZE")

if __name__ == "__main__":
    main()

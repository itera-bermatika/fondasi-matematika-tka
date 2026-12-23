#!/usr/bin/env python3
"""R7I design matrix validation; does not certify production controls."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1] / "content/p03"
d = json.loads((root / "a3-r7i-gap-remediation-and-security-verification-matrix.json").read_text(encoding="utf-8"))
g = json.loads((root / "a3-r7h-ci-and-security-architecture-consistency-audit.json").read_text(encoding="utf-8"))
a = json.loads((root / "a3-r7g-secure-review-architecture-and-acceptance.json").read_text(encoding="utf-8"))
assert {x["gap"] for x in d["gap_resolutions"]} == {x["id"] for x in g["crosswalk"]["gaps"]}
assert {x["id"] for x in d["security_verification_matrix"]} == {x["id"] for x in a["security_acceptance_criteria"]}
assert len(d["security_verification_matrix"]) == 10
assert all(x["test_result"] == "NOT_RUN" and x["evidence_reference"] is None for x in d["security_verification_matrix"])
assert d["owner_register"]["appointments_verified"] is False
assert all(v is None for k,v in d["owner_register"].items() if k != "appointments_verified")
assert "approve_review" in d["service_identity"]["denied"]
assert "publish_content" in d["service_identity"]["denied"]
assert "inherit_approved_status" in d["revision_protocol"]["forbidden"]
assert "prior_record_immutable" in d["revision_protocol"]["requirements"]
assert d["gates"]["real_review_intake"] == "BLOCKED"
assert d["gates"]["academic_freeze"] == "DO_NOT_FREEZE"
print("PASS R7I: 5 gaps traced, AC01-AC10 traced, all evidence pending; no real approval")

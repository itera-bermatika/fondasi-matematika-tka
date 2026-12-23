#!/usr/bin/env python3
"""R7G design-contract tests; not a production security certification."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "content/p03/a3-r7g-secure-review-architecture-and-acceptance.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["status"] == "PROPOSED_ARCHITECTURE_NOT_DEPLOYED"
assert len(d["security_acceptance_criteria"]) == 10
assert len({x["id"] for x in d["security_acceptance_criteria"]}) == 10
assert len(d["threats"]) == 6
assert len({x["role"] for x in d["roles"]}) == len(d["roles"])
assert d["release_gates"]["real_review_intake"] == "BLOCKED"
assert d["release_gates"]["academic_freeze"] == "DO_NOT_FREEZE"
assert d["counts"]["independent_signoffs"] == 0
assert all(x["test"] for x in d["security_acceptance_criteria"])
assert d["deployment_options"][0]["preferred"] is True
print("PASS R7G: architecture contract, 10 acceptance criteria, blocked real intake, DO_NOT_FREEZE")

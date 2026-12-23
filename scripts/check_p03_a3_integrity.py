#!/usr/bin/env python3
"""P03-A3 academic data integrity checks; not a substitute for normative review."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(name):
    return json.loads((ROOT / "content" / "p03" / name).read_text(encoding="utf-8"))

m = load("a3-learning-competency-map.json")["entries"]
u = load("a3-r2-learning-units.json")["units"]
e = load("a3-r6g-normative-row-evidence.json")["rows"]
v = load("a3-r6-academic-verification-register.json")
edges = v["prerequisite_edges"]
def unique(items, key):
    vals = [x[key] for x in items]
    assert len(vals) == len(set(vals)), f"duplicate {key}"
    return set(vals)
mi, ui, ei = unique(m, "id"), unique(u, "subelement_id"), unique(e, "id")
assert len(mi) == 31 and mi == ui == ei, "31-row crosswalk mismatch"
by_m = {x["id"]: x for x in m}
by_u = {x["subelement_id"]: x for x in u}
by_e = {x["id"]: x for x in e}
for key in sorted(mi):
    assert by_m[key]["scope_text"] == by_u[key]["content_scope_draft"], key
    assert by_m[key]["scope_text"] == by_e[key]["editorial_scope"], f"evidence scope drift: {key}"
    assert by_m[key]["competency_text"] == by_e[key]["editorial_competency"], f"evidence competency drift: {key}"
    assert by_e[key]["source_page_checked"], f"missing source-page flag: {key}"
assert len(edges) == 39
assert all(x["from"] in mi and x["to"] in mi and x["from"] != x["to"] for x in edges)
assert len({(x["from"], x["to"]) for x in edges}) == len(edges), "duplicate edge"
graph = {x: [] for x in mi}
for edge in edges:
    graph[edge["from"]].append(edge["to"])
visiting, visited = set(), set()
def walk(node):
    assert node not in visiting, f"cycle at {node}"
    if node in visited:
        return
    visiting.add(node)
    for dest in graph[node]:
        walk(dest)
    visiting.remove(node)
    visited.add(node)
for node in graph:
    walk(node)
assert not any(x.get("academic_signoff") for x in m), "unexpected signoff"
print("PASS: 31 IDs, matrix/unit/evidence text, 39 edges, acyclic graph")
print("NOT TESTED: normative verbatim equivalence, independent signoff, GitHub CI result")

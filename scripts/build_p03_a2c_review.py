"""Materialize a reviewable 110-indicator mapping without claiming competency validation.

Run: python scripts/build_p03_a2c_review.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "content" / "p03"

def build():
    crosswalk = json.loads((DATA / "a2c-normative-crosswalk.json").read_text(encoding="utf-8"))
    config = json.loads((DATA / "a2c-normative-subelement-rules.json").read_text(encoding="utf-8"))
    source = json.loads((DATA / "daya-serap-2025-2026.json").read_text(encoding="utf-8"))
    original = {(d["id"], i["indicator_number"]): i for d in source["datasets"] for i in d["indicators"]}
    rows = []
    for item in crosswalk["rows"]:
        key = (item["dataset_id"], item["indicator_number"])
        assert key in original, key
        rule = config["rules"][item["dataset_id"]][item["portal_subelement"]]
        normative_element = rule[0]
        page_start = rule[1]
        page_end = rule[2] if len(rule) > 2 and isinstance(rule[2], int) else page_start
        normative_subelement = rule[3] if len(rule) > 3 else (
            rule[2] if len(rule) > 2 and isinstance(rule[2], str) else item["portal_subelement"]
        )
        rows.append({
            "dataset_id": item["dataset_id"],
            "indicator_number": item["indicator_number"],
            "portal_element": item["portal_element"],
            "portal_subelement": item["portal_subelement"],
            "portal_competency": item["portal_competency"],
            "portal_indicator": item["portal_indicator"],
            "portal_percentage": item["portal_percentage"],
            "regulation": config["sources"][item["dataset_id"]],
            "normative_element_candidate": normative_element,
            "normative_subelement_candidate": normative_subelement,
            "printed_page_start": page_start,
            "printed_page_end": page_end,
            "competency_text_in_regulation": None,
            "scope_boundary_in_regulation": None,
            "competency_match": "pending-manual-review",
            "reviewer": None,
            "review_note": None,
        })
    assert len(rows) == len(original) == 110
    return {"schema_version": "0.3", "status": "NOT FROZEN", "mapping_level": "subelement-candidate",
            "disclaimer": "Page and subelement candidates are NOT confirmed competency matches.",
            "rows": rows}

if __name__ == "__main__":
    out = DATA / "a2c-competency-review-queue.json"
    out.write_text(json.dumps(build(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote 110-row academic review queue:", out)

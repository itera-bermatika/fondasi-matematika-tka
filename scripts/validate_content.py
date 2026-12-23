#!/usr/bin/env python3
"""P02-A: validate unit JSON against the repository's JSON Schema subset and editorial gates.
No third-party dependencies; usage: python3 scripts/validate_content.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "content/schema/unit.schema.json"
DATA = ROOT / "content/examples"
STATUS = ("draft", "math-reviewed", "tka-reviewed", "published")


def schema_errors(value, schema, location="$"):
    errors = []
    types = schema.get("type")
    if types is not None:
        options = types if isinstance(types, list) else [types]
        matches = {
            "object": lambda x: isinstance(x, dict),
            "array": lambda x: isinstance(x, list),
            "string": lambda x: isinstance(x, str),
            "null": lambda x: x is None,
            "integer": lambda x: isinstance(x, int) and not isinstance(x, bool),
            "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
            "boolean": lambda x: isinstance(x, bool),
        }
        if not any(matches[t](value) for t in options):
            return [f"{location}: expected {options}, got {type(value).__name__}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{location}: invalid enum value {value!r}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{location}: string too short")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{location}: invalid pattern")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{location}: too few items")
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(schema_errors(item, schema["items"], f"{location}[{i}]"))
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{location}.{key}: missing required property")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value.keys() - properties.keys():
                errors.append(f"{location}.{key}: unknown property")
        for key, spec in properties.items():
            if key in value:
                errors.extend(schema_errors(value[key], spec, f"{location}.{key}"))
    return errors


def editorial_errors(unit):
    errors = []
    if not isinstance(unit, dict):
        return ["$: expected object"]
    status = unit.get("status")
    if status not in STATUS:
        return errors  # schema validator reports this
    review = unit.get("review")
    if not isinstance(review, dict):
        return errors
    if status in ("math-reviewed", "tka-reviewed", "published") and not review.get("math_reviewer"):
        errors.append("$.review.math_reviewer: required for reviewed content")
    if status in ("tka-reviewed", "published"):
        if not review.get("tka_reviewer"):
            errors.append("$.review.tka_reviewer: required for TKA review")
        if not unit.get("source_refs"):
            errors.append("$.source_refs: verified references required for TKA review")
    if status != "draft" and not review.get("reviewed_at"):
        errors.append("$.review.reviewed_at: required for reviewed content")
    return errors


def validate(unit, schema):
    return schema_errors(unit, schema) + editorial_errors(unit)


def main():
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    paths = sorted(DATA.rglob("*.json"))
    if not paths:
        print("FAIL: no content JSON files found")
        return 1
    failures = 0
    for path in paths:
        try:
            unit = json.loads(path.read_text(encoding="utf-8"))
            issues = validate(unit, schema)
        except (OSError, json.JSONDecodeError) as exc:
            issues = [str(exc)]
        if issues:
            failures += 1
            print(f"FAIL {path.relative_to(ROOT)}")
            for issue in issues:
                print("  -", issue)
        else:
            print(f"PASS {path.relative_to(ROOT)}")
    print(f"{len(paths) - failures}/{len(paths)} content files passed")
    return int(failures != 0)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Extract indicator hierarchy from four user-saved TKA daya-serap HTML files.

Usage: python scripts/extract_p03_dayaserap.py SD.html SMP.html SMA.html SMA_LANJUT.html > output.json
Dependencies: beautifulsoup4 (pip install beautifulsoup4).
Inputs order is fixed. Does not fetch private pages or infer example-question content.
"""
import hashlib
import json
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup

CONFIG = [
    ("sd", "matematika", 30),
    ("smp", "matematika", 30),
    ("sma-smk", "matematika", 25),
    ("sma-smk", "matematika-lanjut", 25),
]

def extract(path, level, subject, expected):
    raw = Path(path).read_bytes()
    soup = BeautifulSoup(raw, "html.parser")
    button = soup.find("button", string=lambda t: t and "Lihat Soal" in t)
    if button is None or button.find_parent("table") is None:
        raise ValueError(f"{path}: hierarchy table not found")
    element = subelement = competency = None
    elements, subelements, indicators = [], [], []
    for tr in button.find_parent("table").select("tr"):
        cells = tr.find_all("td", recursive=False)
        if len(cells) < 2:
            continue
        first = cells[0]
        label = first.get_text(" ", strip=True)
        try:
            percentage = float(cells[1].get_text(" ", strip=True).replace("%", ""))
        except ValueError:
            continue
        classes = first.get("class", [])
        if "font-bold" in classes:
            element = re.sub(r"^\\d+\\.\\s*", "", label)
            subelement = competency = None
            elements.append({"name": element, "percentage": percentage})
        elif "font-semibold" in classes:
            subelement = label
            competency = None
            subelements.append({"element": element, "name": subelement, "percentage": percentage})
        elif "text-gray-700" in classes:
            competency = label
        elif "text-gray-600" in classes and "Lihat Soal" in tr.get_text(" ", strip=True):
            match = re.search(r"\\((\\d+)\\)\\s*$", label)
            if not match or not all([element, subelement, competency]):
                raise ValueError(f"{path}: malformed indicator: {label}")
            indicators.append({
                "indicator_number": int(match.group(1)),
                "element": element,
                "subelement": subelement,
                "competency": competency,
                "indicator": re.sub(r"^•\\s*", "", label[:match.start()].strip()),
                "percentage": percentage,
                "example_question_label": "Lihat Soal",
                "example_question_content_captured": False,
            })
    numbers = sorted(x["indicator_number"] for x in indicators)
    if numbers != list(range(1, expected + 1)):
        raise ValueError(f"{path}: expected 1..{expected}; got {numbers}")
    return {
        "id": level + "-" + subject,
        "level": level,
        "subject": subject,
        "academic_year": "2025/2026",
        "scope": "Nasional",
        "source_file": Path(path).name,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_url": "https://tka.kemendikdasmen.go.id/hasiltka/daya-serap",
        "elements": elements,
        "subelements": subelements,
        "indicators": sorted(indicators, key=lambda x: x["indicator_number"]),
    }

def main():
    if len(sys.argv) != 5:
        raise SystemExit("Provide SD.html SMP.html SMA.html SMA_LANJUT.html in that order")
    datasets = [extract(path, *cfg) for path, cfg in zip(sys.argv[1:], CONFIG)]
    print(json.dumps({"schema_version": "0.1", "datasets": datasets}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

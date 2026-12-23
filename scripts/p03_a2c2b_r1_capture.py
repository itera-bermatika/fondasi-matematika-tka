#!/usr/bin/env python3
"""Operator-assisted Playwright pilot; never bypasses portal access controls.

pip install playwright
python -m playwright install chromium
python scripts/p03_a2c2b_r1_capture.py --dataset sd-matematika --numbers 23,5,7,8,9
The operator selects the requested level and subject in the opened browser first.
Outputs only local evidence; no credentials, cookies, or HAR files are saved.
"""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

URL = "https://tka.kemendikdasmen.go.id/hasiltka/daya-serap"
DATASETS = ("sd-matematika", "smp-matematika", "sma-smk-matematika", "sma-smk-matematika-lanjut")


def parse_numbers(value):
    numbers = [int(n.strip()) for n in value.split(",")]
    if not numbers or len(set(numbers)) != len(numbers) or any(n < 1 or n > 30 for n in numbers):
        raise ValueError("Expected unique comma-separated indicator numbers 1..30")
    return numbers


def locate_indicator_button(page, number):
    """Find the row whose indicator label ends with '(N)' and has Lihat Soal."""
    rows = page.locator("tr").filter(has=page.get_by_role("button", name=re.compile("Lihat Soal", re.I)))
    matching = []
    for i in range(rows.count()):
        row = rows.nth(i)
        text = row.inner_text(timeout=5000)
        if re.search(r"\\(\\s*" + str(number) + r"\\s*\\)", text):
            matching.append(row)
    if len(matching) != 1:
        raise RuntimeError(f"Indicator {number}: expected exactly one matching row, found {len(matching)}")
    return matching[0].get_by_role("button", name=re.compile("Lihat Soal", re.I))


def capture_one(page, dataset, number, output_dir):
    before = page.locator("body").inner_text(timeout=10000)
    locate_indicator_button(page, number).click(timeout=10000)
    page.wait_for_timeout(900)
    after = page.locator("body").inner_text(timeout=10000)
    dialogs = page.get_by_role("dialog")
    dialog_text = dialogs.last.inner_text(timeout=5000) if dialogs.count() else ""
    if not dialog_text:
        # Non-semantic modals: capture only newly appended text as provisional.
        dialog_text = after[len(before):] if after.startswith(before) else ""
    stamp = datetime.now(timezone.utc).isoformat()
    base = f"{dataset}-{number:02d}"
    shot = output_dir / f"{base}.png"
    page.screenshot(path=str(shot), full_page=True)
    evidence = {
        "dataset_id": dataset, "indicator_number": number, "captured_at_utc": stamp,
        "source_url": page.url, "screenshot": shot.name,
        "screenshot_sha256": hashlib.sha256(shot.read_bytes()).hexdigest(),
        "dialog_text": dialog_text.strip(),
        "capture_quality": "unverified-needs-manual-review",
        "warning": "Screenshot may include unrelated visible page content. Review before sharing.",
    }
    (output_dir / f"{base}.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Captured {base}; dialog text length={len(dialog_text)}. Close the modal manually if needed.")
    input("Close the modal in the browser, then press Enter to continue...")
    return evidence


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", choices=DATASETS, required=True)
    parser.add_argument("--numbers", default="23,5,7,8,9")
    parser.add_argument("--out", default="p03-a2c2b-r1-local-evidence")
    args = parser.parse_args()
    numbers = parse_numbers(args.numbers)
    output = Path(args.out).resolve()
    output.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=45000)
        print(f"Select dataset {args.dataset} in the portal. Confirm the visible indicator list.")
        input("When the correct indicator table is visible, press Enter...")
        results = []
        for number in numbers:
            try:
                results.append(capture_one(page, args.dataset, number, output))
            except Exception as exc:
                results.append({"dataset_id":args.dataset,"indicator_number":number,
                                "capture_quality":"failed","error":str(exc)})
                print(f"Indicator {number} failed: {exc}")
        (output / "manifest.json").write_text(json.dumps(results, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        context.close()
        browser.close()
    print(f"Pilot completed: {output}; inspect screenshots and manifest before sharing.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate the public-safe R8F47 pilot evidence register; never infer academic approval."""
import csv
import re
from pathlib import Path

FILE = Path(__file__).resolve().parents[2] / "content/p03/a3-r8f47-pilot-evidence-register.csv"
HEADER = "record_type,record_id,unit,session_code,session_date,baseline_commit,consent_confirmed,observation_id,status,severity,description,evidence_reference,owner_role,fix_commit,retest_status,gate_decision".split(",")
TYPES = {"SESSION_PLAN", "OBSERVATION", "FINDING"}
STATUS = {"NOT_TESTED", "PASS", "FAIL", "BLOCKED"}
SEVERITY = {"BLOCKER", "MAJOR", "MINOR", "ENHANCEMENT"}
OBS = {f"OBS-SD-{n:02}" for n in range(1,5)} | {f"OBS-SMP-{n:02}" for n in range(1,5)} | {"OBS-UI-01"}
SHA = re.compile(r"[0-9a-f]{40}\Z")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
EMAIL = re.compile(r"(?i)\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b")

def validate(path=FILE):
    errors = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != HEADER:
            return ["Header tidak sesuai kontrak 16 kolom"]
        rows = list(reader)
    if not rows:
        errors.append("Register tidak boleh kosong")
    seen = set()
    plans = set()
    for n, row in enumerate(rows, start=2):
        prefix = f"baris {n}: "
        if None in row or any(v is None for v in row.values()):
            errors.append(prefix + "jumlah kolom tidak tepat")
            continue
        typ, unit, rid = row["record_type"], row["unit"], row["record_id"]
        if typ not in TYPES or unit not in {"SD", "SMP"}:
            errors.append(prefix + "tipe atau unit tidak valid")
        if not rid or rid in seen:
            errors.append(prefix + "record_id kosong atau duplikat")
        seen.add(rid)
        if EMAIL.search(",".join(row.values())):
            errors.append(prefix + "alamat email tidak boleh masuk register publik")
        if row["baseline_commit"] and not SHA.fullmatch(row["baseline_commit"]):
            errors.append(prefix + "SHA baseline tidak valid")
        if row["fix_commit"] and not SHA.fullmatch(row["fix_commit"]):
            errors.append(prefix + "SHA perbaikan tidak valid")
        if row["session_date"] and not DATE.fullmatch(row["session_date"]):
            errors.append(prefix + "tanggal harus YYYY-MM-DD")
        if row["consent_confirmed"] not in {"", "YES", "NO"}:
            errors.append(prefix + "status izin tidak valid")
        if row["status"] not in STATUS:
            errors.append(prefix + "status tidak valid")
        if row["severity"] and row["severity"] not in SEVERITY:
            errors.append(prefix + "severity tidak valid")
        if row["gate_decision"] not in {"", "NO_GO", "PENDING"}:
            errors.append(prefix + "register tidak berwenang menyatakan GO")
        if typ == "SESSION_PLAN":
            plans.add(unit)
            if row["status"] != "NOT_TESTED" or row["gate_decision"] != "NO_GO":
                errors.append(prefix + "rencana harus NOT_TESTED/NO_GO")
            if any(row[k] for k in ("session_code","session_date","consent_confirmed","observation_id","severity","evidence_reference","fix_commit","retest_status")):
                errors.append(prefix + "rencana tidak boleh berisi bukti sesi atau hasil")
        else:
            if not all(row[k] for k in ("session_code","session_date","baseline_commit","evidence_reference")):
                errors.append(prefix + "catatan hasil wajib memiliki sesi, tanggal, SHA, dan bukti")
            if row["consent_confirmed"] != "YES":
                errors.append(prefix + "hasil sesi memerlukan konfirmasi izin")
            if typ == "OBSERVATION" and row["observation_id"] not in OBS:
                errors.append(prefix + "kode observasi tidak dikenal")
            if typ == "FINDING" and (not row["severity"] or not row["description"]):
                errors.append(prefix + "temuan perlu severity dan deskripsi")
            if row["status"] == "PASS" and not row["evidence_reference"]:
                errors.append(prefix + "PASS tanpa bukti")
            if row["gate_decision"] != "NO_GO":
                errors.append(prefix + "hasil belum dapat membuka gate pilot")
    if plans != {"SD", "SMP"}:
        errors.append("Wajib ada rencana SD dan SMP")
    return errors

if __name__ == "__main__":
    issues = validate()
    if issues:
        for issue in issues:
            print("ERROR:", issue)
        raise SystemExit(1)
    print("R8F47 register schema and conservative gate: PASS (not pilot approval)")

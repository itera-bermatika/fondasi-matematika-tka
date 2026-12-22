#!/usr/bin/env python3
"""Pemeriksaan regresi statis MVP v0.1; jalankan: python3 tests/smoke.py"""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "assets/css/styles.css").read_text(encoding="utf-8")
js = (root / "assets/js/app.js").read_text(encoding="utf-8")
checks = {
    "HTML bahasa Indonesia": 'lang="id"' in html,
    "Viewport responsif": 'name="viewport"' in html,
    "CSS eksternal": 'href="assets/css/styles.css"' in html,
    "JS eksternal": 'src="assets/js/app.js"' in html,
    "Skip link": 'class="skip"' in html,
    "Area jenjang": 'id="levels"' in html,
    "Area latihan": 'id="quiz"' in html,
    "Tiga jenjang": all(f'id:"{x}"' in js for x in ("SD", "SMP", "SMA")),
    "Jawaban dan pembahasan": all(s in js for s in ("correct:", "explain:", "Periksa jawaban")),
    "Aksesibilitas dasar": 'aria-pressed' in js and 'aria-expanded' in js,
    "Media query mobile": "@media(max-width:760px)" in css,
    "Preferensi gerak": "prefers-reduced-motion" in css,
}
for name, passed in checks.items():
    print(f'{"PASS" if passed else "FAIL"} — {name}')
assert all(checks.values()), "Pemeriksaan regresi statis gagal"
print(f"{len(checks)} pemeriksaan statis lulus; pengujian browser tetap diperlukan.")

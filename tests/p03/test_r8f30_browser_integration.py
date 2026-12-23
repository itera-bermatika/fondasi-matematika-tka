"""R8F30: Chromium browser integration and responsive checks; run with pytest."""
from pathlib import Path
from urllib.parse import urljoin
import os
import pytest
from playwright.sync_api import sync_playwright

BASE = os.environ.get("R8F30_BASE_URL", "http://127.0.0.1:8765/")
PAGE = urljoin(BASE, "content/p03/a3-r8f28-student-learning-preview.html")
BASELINE = urljoin(BASE, "content/p03/a3-r8f5-visual-test-harness.html")

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()

@pytest.mark.parametrize("width,height", [(360,780),(1280,800)])
def test_navigation_assets_and_layout(browser,width,height):
    context = browser.new_context(viewport={"width":width,"height":height},accept_downloads=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    response = page.goto(PAGE,wait_until="networkidle")
    assert response.status == 200
    assert page.locator("html").get_attribute("lang") == "id"
    page.get_by_role("link",name="SMP — Persamaan linear").click()
    assert page.evaluate("location.hash") == "#smp"
    page.get_by_role("link",name="SD — Pecahan senilai").click()
    assert page.evaluate("location.hash") == "#sd"
    assert page.locator("textarea").count() == 5
    for img in page.locator("img").all():
        assert img.get_attribute("alt")
        assert img.evaluate("(e)=>e.complete && e.naturalWidth>0")
    assert page.locator("body").evaluate("(e)=>e.scrollWidth <= window.innerWidth + 2"), "Horizontal page overflow"
    assert not errors, errors
    context.close()

def test_download_and_content(browser):
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()
    page.goto(PAGE)
    answers = {"sd-l2":"Alasan SD khusus 1","sd-t1":"Jawaban SD transfer","smp-p1":"Alasan SMP","smp-l1":"Penyelesaian SMP","smp-t1":"Model transfer"}
    for key,value in answers.items():
        page.locator("#"+key).fill(value)
    with page.expect_download() as event:
        page.get_by_role("button",name="Unduh catatan jawaban").click()
    download = event.value
    assert download.suggested_filename == "catatan-belajar-r8f28.txt"
    content = Path(download.path()).read_text(encoding="utf-8")
    for value in answers.values():
        assert value in content
    assert "9/12 = 3/4" not in page.content()
    assert page.get_by_role("status").inner_text()
    context.close()

def test_baseline_regression(browser):
    page = browser.new_page(viewport={"width":360,"height":780})
    response = page.goto(BASELINE)
    assert response.status == 200
    assert page.locator("img").count() == 4
    for img in page.locator("img").all():
        assert img.evaluate("(e)=>e.complete && e.naturalWidth>0")
    page.close()

def test_keyboard_navigation(browser):
    page = browser.new_page()
    page.goto(PAGE)
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.classList.contains('skip')")
    page.keyboard.press("Enter")
    assert page.evaluate("location.hash") == "#main"
    page.close()

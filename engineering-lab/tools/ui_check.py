"""Optional Playwright checks of the offline HTML, using an in-memory page."""

import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

folder = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parents[1] / "reports"
)
data = json.loads((folder / "run.json").read_text())["http"]["stages"]
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    for width in (375, 1100):
        page = browser.new_page(viewport={"width": width, "height": 820}, offline=True)
        page.set_content((folder / "index.html").read_text())
        for q in (50, 99, 95):
            page.get_by_role("button", name=f"P{q}").click()
            assert page.locator(".line b").all_text_contents() == [
                f"{data[k][f'p{q}_ms']:.3f} ms"
                for k in ["unindexed", "indexed", "recheck"]
            ]
        page.locator("summary").click()
        assert "catalog_idx" in page.locator("details").inner_text()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("summary").click()
        page.mouse.move(0, 0)
        if width == 1100:
            page.screenshot(path=folder / "preview.png")
        page.close()
        print(f"PASS · {width}px")
    browser.close()

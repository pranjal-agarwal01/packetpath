"""Render the channel's still graphics (profile picture, reel covers) from brand/src/*.html.

    python brand/render.py profile 1080 1080
    python brand/render.py cover-sd01 1080 1920

Writes brand/<name>.png. Uses the Playwright Chromium already installed on this machine.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent


def main(name, width, height):
    page_file = HERE / "src" / f"{name}.html"
    out = HERE / f"{name}.png"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto(page_file.as_uri())
        page.wait_for_function("window.__ready === true")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(200)
        page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": width, "height": height})
        browser.close()
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))

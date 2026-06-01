#!/usr/bin/env python3
"""Export HTML slides to PPTX by screenshotting each slide."""

import os
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches, Emu

HTML_PATH = Path(__file__).parent / "index.html"
OUTPUT = Path(__file__).parent / "AI-Nang-Suat-Lam-Viec-10KN.pptx"

# 16:9 widescreen
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
VIEWPORT_W = 1920
VIEWPORT_H = 1080

def main():
    tmpdir = tempfile.mkdtemp()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": VIEWPORT_W, "height": VIEWPORT_H})
        page.goto(f"file://{HTML_PATH.resolve()}")
        page.wait_for_load_state("networkidle")

        # Get total slide count
        total = page.evaluate("document.querySelectorAll('.slide').length")
        print(f"Found {total} slides")

        screenshots = []
        for i in range(total):
            # Navigate to slide
            page.evaluate(f"current = {i}; show({i});")
            page.wait_for_timeout(300)

            # Hide nav bar for clean screenshot
            page.evaluate("document.getElementById('nav').style.display = 'none'")
            page.evaluate("document.getElementById('progress').style.display = 'none'")

            # Screenshot
            path = os.path.join(tmpdir, f"slide_{i:02d}.png")
            page.screenshot(path=path, type="png")
            screenshots.append(path)
            print(f"  Captured slide {i+1}/{total}")

        browser.close()

    # Build PPTX
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    for img_path in screenshots:
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
        slide.shapes.add_picture(img_path, Emu(0), Emu(0), SLIDE_W, SLIDE_H)

    prs.save(str(OUTPUT))
    print(f"\nSaved: {OUTPUT}")
    print(f"Total slides: {len(prs.slides)}")

    # Cleanup
    for f in screenshots:
        os.remove(f)
    os.rmdir(tmpdir)

if __name__ == "__main__":
    main()

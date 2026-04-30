"""Phase 2 — Elementor mirror for the new Media AI page.

Same approach as build_v2_home.py — slices `wp-adtv-new/media-ai.html` <main>
into per-section HTML widgets, concatenates the prototype CSS for page-level
Custom CSS injection.

Output: wp-fix/v2_pages/v2_media_ai.elementor.json
        wp-fix/v2_pages/v2_media_ai.custom_css.css

Note: The Media AI page also has a small page-local <style> block in the head
(the .e-pricing rules). That's appended to the custom CSS output here so the
page renders identically to the prototype.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from v2 import css_inject, extract, img_rewrite, widgets

OUT_DIR = os.path.join(os.path.dirname(__file__), "v2_pages")
OUT_JSON = os.path.join(OUT_DIR, "v2_media_ai.elementor.json")
OUT_CSS = os.path.join(OUT_DIR, "v2_media_ai.custom_css.css")

PROTOTYPE = "media-ai.html"


def _extract_inline_style(filename: str) -> str:
    """Return the contents of the page-local <style>...</style> block, if any."""
    root = Path(__file__).resolve().parent.parent / "wp-adtv-new"
    html = (root / filename).read_text(encoding="utf-8")
    m = re.search(r"<style>([\s\S]*?)</style>", html)
    return m.group(1) if m else ""


def build() -> tuple[list[dict[str, Any]], str]:
    header, drawer, footer = extract.extract_chrome(PROTOTYPE)
    sections = extract.extract_sections(PROTOTYPE)

    elementor: list[dict[str, Any]] = []
    chrome_html = "\n".join(filter(None, [header, drawer]))
    if chrome_html:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(chrome_html),
                section_class="e-page-chrome e-page-chrome--top",
                full_width=True,
            )
        )

    for block in sections:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(block.html),
                section_class=f"e-section--{block.label}",
                full_width=True,
            )
        )

    if footer:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(footer),
                section_class="e-page-chrome e-page-chrome--bottom",
                full_width=True,
            )
        )

    base_css = css_inject.load_concat_css()
    inline = _extract_inline_style(PROTOTYPE)
    custom_css = base_css
    if inline:
        custom_css += f"\n\n/* === media-ai.html page-local <style> === */\n{inline}"
    return elementor, custom_css


def write() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    elementor, custom_css = build()
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(elementor, f, ensure_ascii=False, indent=2)
    with open(OUT_CSS, "w", encoding="utf-8") as f:
        f.write(custom_css)
    print(f"WROTE {OUT_JSON}  ({len(elementor)} sections)")
    print(f"WROTE {OUT_CSS}    ({len(custom_css):,} chars)")


if __name__ == "__main__":
    write()

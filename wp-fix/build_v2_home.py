"""Phase 2 — Elementor mirror for the new Home page.

Reads the prototype `wp-adtv-new/index.html`, slices the top-level <main> blocks,
emits an Elementor `_elementor_data` array where each block is its own section
containing one HTML widget. The header/drawer become the top section and the
footer becomes the bottom section.

All component CSS from the prototype is concatenated and intended to be set as
the page's Custom CSS via the Elementor MCP `update_page` API.

Output: wp-fix/v2_pages/v2_home.elementor.json
        wp-fix/v2_pages/v2_home.custom_css.css
"""
from __future__ import annotations

import json
import os
from typing import Any

from v2 import css_inject, extract, img_rewrite, widgets

OUT_DIR = os.path.join(os.path.dirname(__file__), "v2_pages")
OUT_JSON = os.path.join(OUT_DIR, "v2_home.elementor.json")
OUT_CSS = os.path.join(OUT_DIR, "v2_home.custom_css.css")

PROTOTYPE = "index.html"


def build() -> tuple[list[dict[str, Any]], str]:
    """Return (elementor_data_list, custom_css_string)."""
    header, drawer, footer = extract.extract_chrome(PROTOTYPE)
    sections = extract.extract_sections(PROTOTYPE)

    if not sections:
        raise RuntimeError(f"No <section> blocks extracted from {PROTOTYPE}")

    elementor: list[dict[str, Any]] = []

    # 1. Header + drawer in the first full-width section
    chrome_html = "\n".join(filter(None, [header, drawer]))
    if chrome_html:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(chrome_html),
                section_class="e-page-chrome e-page-chrome--top",
                full_width=True,
            )
        )

    # 2. One section per <main> block, full-width, class derived from label
    for block in sections:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(block.html),
                section_class=f"e-section--{block.label}",
                full_width=True,
            )
        )

    # 3. Footer
    if footer:
        elementor.append(
            widgets.section_with_html(
                img_rewrite.rewrite_html(footer),
                section_class="e-page-chrome e-page-chrome--bottom",
                full_width=True,
            )
        )

    custom_css = css_inject.load_concat_css()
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

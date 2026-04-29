"""Concatenate the prototype CSS into a single string for Elementor page-custom-CSS.

The prototype lives at `wp-adtv-new/assets/css/*.css`. We read every file in the
right order (tokens → base → layout → components/*) and return the joined string.

Used at build time to inject page-scoped CSS into the Elementor page settings.
"""
from __future__ import annotations

import os
from pathlib import Path

PROTOTYPE_ROOT = Path(__file__).resolve().parents[2] / "wp-adtv-new" / "assets" / "css"

# Order matters: tokens first, then base, then layout, then components.
LOAD_ORDER: list[str] = [
    "tokens.css",
    "base.css",
    "layout.css",
    "components/header.css",
    "components/footer.css",
    "components/hero.css",
    "components/credibility.css",
    "components/splitter.css",
    "components/marquee.css",
    "components/floating-card.css",
    "components/episode-grid.css",
    "components/platform-grid.css",
    "components/host-grid.css",
    "components/promo-block.css",
    "components/testimonial.css",
    "components/faq.css",
    "components/roi-calc.css",
    "components/reveal.css",
]


def load_concat_css() -> str:
    """Read all prototype CSS files in load order, return concatenated string."""
    parts: list[str] = []
    for rel in LOAD_ORDER:
        p = PROTOTYPE_ROOT / rel
        if not p.exists():
            raise FileNotFoundError(f"Missing prototype CSS: {p}")
        parts.append(f"/* === {rel} === */\n{p.read_text(encoding='utf-8')}")
    return "\n\n".join(parts)


def load_component_html(filename: str) -> str:
    """Read a section of the prototype HTML for embedding in an Elementor HTML widget.

    Reads `wp-adtv-new/<filename>` and returns the raw text. The caller is
    responsible for slicing the relevant <section> out.
    """
    root = Path(__file__).resolve().parents[2] / "wp-adtv-new"
    p = root / filename
    return p.read_text(encoding="utf-8")

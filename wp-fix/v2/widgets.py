"""Minimal Elementor widget/section builders for the Phase 2 mirror.

We only need a small subset:
  - section() — top-level Elementor section with optional bg/padding
  - column() — flex column inside a section
  - html_widget() — html widget (used for HTML mirroring of prototype sections)
"""
from __future__ import annotations

import secrets
from typing import Any


def nid() -> str:
    """Elementor element id (7 hex chars)."""
    return secrets.token_hex(4)[:7]


def html_widget(
    html: str,
    *,
    css_classes: str | None = None,
) -> dict[str, Any]:
    """Single Elementor HTML widget."""
    s: dict[str, Any] = {"html": html}
    if css_classes:
        s["_css_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "html",
        "settings": s,
        "elements": [],
    }


def column(
    elements: list[dict[str, Any]],
    *,
    width_size: int = 100,
    css_classes: str | None = None,
    padding: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Elementor column wrapper around widgets."""
    s: dict[str, Any] = {"_column_size": width_size, "_inline_size": None}
    if css_classes:
        s["_css_classes"] = css_classes
    if padding:
        s["padding"] = {"unit": "px", **padding, "isLinked": False}
    return {
        "id": nid(),
        "elType": "column",
        "settings": s,
        "elements": elements,
        "isInner": False,
    }


def section(
    columns: list[dict[str, Any]],
    *,
    css_classes: str | None = None,
    full_width: bool = False,
    background_color: str | None = None,
    padding_top: int | None = None,
    padding_bottom: int | None = None,
) -> dict[str, Any]:
    """Top-level Elementor section."""
    s: dict[str, Any] = {"structure": "10"}
    if full_width:
        s["layout"] = "full_width"
        s["stretch_section"] = "section-stretched"
    else:
        s["layout"] = "boxed"
    if css_classes:
        s["_css_classes"] = css_classes
    if background_color:
        s["background_background"] = "classic"
        s["background_color"] = background_color
    if padding_top is not None or padding_bottom is not None:
        s["padding"] = {
            "unit": "px",
            "top": str(padding_top or 0),
            "right": "0",
            "bottom": str(padding_bottom or 0),
            "left": "0",
            "isLinked": False,
        }
    return {
        "id": nid(),
        "elType": "section",
        "settings": s,
        "elements": columns,
        "isInner": False,
    }


def section_with_html(
    html: str,
    *,
    section_class: str | None = None,
    full_width: bool = True,
) -> dict[str, Any]:
    """Convenience: a full-width section with a single HTML widget inside."""
    widget = html_widget(html)
    col = column([widget], width_size=100)
    return section([col], css_classes=section_class, full_width=full_width)

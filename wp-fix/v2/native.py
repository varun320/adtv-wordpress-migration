"""Native Elementor widget builders for Phase 2 v2 pages.

Each section in the HTML prototype (`wp-adtv-new/*.html`) is composed of native
Elementor widgets — heading, text-editor, button, image, accordion, icon-list —
so editors can change copy, images, and links inside the Elementor UI without
touching HTML. Bespoke layouts (marquees, scroll-snap carousels) fall back to
an `html_widget` shell.

Helpers were extracted from `wp-fix/build_native_home.py` and trimmed to the
options actually needed by the v2 builders.
"""
from __future__ import annotations

import secrets
from typing import Any, Iterable


# ────────────────────────── design tokens ──────────────────────────

PRIMARY = "#057EC0"
PRIMARY_DARK = "#015176"
ACCENT = "#38B8EA"
DARK_TEXT = "#111827"
MUTED_TEXT = "#6B7280"
INK_BG = "#0B1220"
SOFT_BG = "#F1F6F8"
LIGHT_BG = "#EBF5FB"
WHITE = "#FFFFFF"
HERO_OVERLAY = "rgba(2,14,26,0.78)"


def nid() -> str:
    """Elementor element id (7 hex chars)."""
    return secrets.token_hex(4)[:7]


# ────────────────────────── widget builders ──────────────────────────


def heading(
    title: str,
    *,
    header_size: str = "h2",
    align: str | None = None,
    color: str | None = None,
    font_family: str | None = None,
    font_weight: str | int | None = None,
    font_size_px: int | None = None,
    font_size_tablet: int | None = None,
    font_size_mobile: int | None = None,
    letter_spacing: float | None = None,
    line_height: float | None = None,
    transform: str | None = None,
    link_url: str | None = None,
    margin_bottom: int | None = None,
    css_classes: str | None = None,
) -> dict[str, Any]:
    s: dict[str, Any] = {"title": title, "header_size": header_size}
    if align:
        s["align"] = align
    if color:
        s["title_color"] = color
    if any([font_family, font_weight, font_size_px, transform, letter_spacing, line_height]):
        s["typography_typography"] = "custom"
        if font_family:
            s["typography_font_family"] = font_family
        if font_weight is not None:
            s["typography_font_weight"] = str(font_weight)
        if font_size_px is not None:
            s["typography_font_size"] = {"unit": "px", "size": font_size_px}
        if font_size_tablet is not None:
            s["typography_font_size_tablet"] = {"unit": "px", "size": font_size_tablet}
        if font_size_mobile is not None:
            s["typography_font_size_mobile"] = {"unit": "px", "size": font_size_mobile}
        if letter_spacing is not None:
            s["typography_letter_spacing"] = {"unit": "px", "size": letter_spacing}
        if line_height is not None:
            s["typography_line_height"] = {"unit": "em", "size": line_height}
        if transform:
            s["typography_text_transform"] = transform
    if link_url:
        s["link"] = {"url": link_url, "is_external": "", "nofollow": ""}
    if margin_bottom is not None:
        s["_margin"] = {
            "unit": "px",
            "top": "0",
            "right": "0",
            "bottom": str(margin_bottom),
            "left": "0",
            "isLinked": False,
        }
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "heading",
        "settings": s,
        "elements": [],
    }


def text_editor(
    html: str,
    *,
    align: str | None = None,
    color: str | None = None,
    font_family: str = "Lato",
    font_size_px: int | None = None,
    line_height: float | None = None,
    css_classes: str | None = None,
) -> dict[str, Any]:
    s: dict[str, Any] = {"editor": html}
    if align:
        s["align"] = align
    if color:
        s["text_color"] = color
    if any([font_family, font_size_px, line_height]):
        s["typography_typography"] = "custom"
        if font_family:
            s["typography_font_family"] = font_family
        if font_size_px is not None:
            s["typography_font_size"] = {"unit": "px", "size": font_size_px}
        if line_height is not None:
            s["typography_line_height"] = {"unit": "em", "size": line_height}
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "text-editor",
        "settings": s,
        "elements": [],
    }


def button(
    text: str,
    url: str,
    *,
    primary: bool = True,
    size: str = "md",
    is_external: bool = False,
    css_classes: str | None = None,
    bg: str | None = None,
    color: str | None = None,
    hover_bg: str | None = None,
    hover_color: str | None = None,
    border_color: str | None = None,
    border_width_px: int | None = None,
    border_radius_px: int | None = 4,
    font_family: str = "Lato",
    font_weight: str = "700",
    text_transform: str = "uppercase",
    letter_spacing_px: float = 1,
    font_size_px: int = 14,
) -> dict[str, Any]:
    s: dict[str, Any] = {
        "text": text,
        "link": {"url": url, "is_external": "on" if is_external else "", "nofollow": ""},
        "size": size,
        "align": "left",
        "typography_typography": "custom",
        "typography_font_family": font_family,
        "typography_font_weight": font_weight,
        "typography_text_transform": text_transform,
        "typography_letter_spacing": {"unit": "px", "size": letter_spacing_px},
        "typography_font_size": {"unit": "px", "size": font_size_px},
    }
    if primary and bg is None:
        bg = PRIMARY
    if primary and color is None:
        color = WHITE
    if bg:
        s["background_color"] = bg
    if color:
        s["button_text_color"] = color
    if hover_bg:
        s["hover_background_color"] = hover_bg
    if hover_color:
        s["hover_color"] = hover_color
    if border_color:
        s["border_border"] = "solid"
        s["border_color"] = border_color
        s["border_width"] = {
            "unit": "px",
            "top": str(border_width_px or 2),
            "right": str(border_width_px or 2),
            "bottom": str(border_width_px or 2),
            "left": str(border_width_px or 2),
            "isLinked": True,
        }
    if border_radius_px is not None:
        s["border_radius"] = {
            "unit": "px",
            "top": str(border_radius_px),
            "right": str(border_radius_px),
            "bottom": str(border_radius_px),
            "left": str(border_radius_px),
            "isLinked": True,
        }
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "button",
        "settings": s,
        "elements": [],
    }


def image_widget(
    url: str,
    *,
    alt: str | None = None,
    attachment_id: int = 0,
    link_url: str | None = None,
    css_classes: str | None = None,
    size: str = "full",
) -> dict[str, Any]:
    s: dict[str, Any] = {
        "image": {"url": url, "id": attachment_id, "alt": alt or ""},
        "image_size": size,
    }
    if link_url:
        s["link_to"] = "custom"
        s["link"] = {"url": link_url, "is_external": "", "nofollow": ""}
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "image",
        "settings": s,
        "elements": [],
    }


def accordion_widget(
    items: Iterable[tuple[str, str]],
    *,
    css_classes: str | None = None,
) -> dict[str, Any]:
    """items: iterable of (question, html_answer) pairs."""
    tabs = []
    for i, (q, a) in enumerate(items, 1):
        tabs.append({"_id": f"faq{i:02d}", "tab_title": q, "tab_content": a})
    s: dict[str, Any] = {
        "tabs": tabs,
        "title_html_tag": "h3",
        "selected_icon": {"value": "fas fa-plus", "library": "fa-solid"},
        "selected_active_icon": {"value": "fas fa-minus", "library": "fa-solid"},
        "icon_align": "right",
        "border_width": {"unit": "px", "size": 1},
        "border_color": "#E5E7EB",
        "title_background": WHITE,
        "title_color": DARK_TEXT,
        "tab_active_color": PRIMARY,
        "icon_color": MUTED_TEXT,
        "icon_active_color": PRIMARY,
        "content_background_color": WHITE,
        "content_color": "#4B5563",
        "title_typography_typography": "custom",
        "title_typography_font_family": "Lato",
        "title_typography_font_weight": "600",
        "title_typography_font_size": {"unit": "px", "size": 16},
        "title_typography_text_decoration": "none",
        "content_typography_typography": "custom",
        "content_typography_font_family": "Lato",
        "content_typography_font_size": {"unit": "px", "size": 16},
        "content_typography_line_height": {"unit": "em", "size": 1.625},
    }
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "accordion",
        "settings": s,
        "elements": [],
    }


def html_widget(html: str, *, css_classes: str | None = None) -> dict[str, Any]:
    """Bespoke HTML escape hatch — used for marquees, carousels, decorative shells."""
    s: dict[str, Any] = {"html": html}
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "widget",
        "widgetType": "html",
        "settings": s,
        "elements": [],
    }


# ────────────────────────── structural builders ──────────────────────────


def column(
    elements: list[dict[str, Any]],
    *,
    size: int = 100,
    size_tablet: int | None = None,
    size_mobile: int | None = None,
    padding: tuple[int, int, int, int] | None = None,
    custom_css: str | None = None,
    css_classes: str | None = None,
    align_items: str | None = None,
) -> dict[str, Any]:
    s: dict[str, Any] = {"_column_size": size, "_inline_size": None}
    if size_tablet is not None:
        s["_column_size_tablet"] = size_tablet
    if size_mobile is not None:
        s["_column_size_mobile"] = size_mobile
    if padding:
        s["padding"] = {
            "unit": "px",
            "top": str(padding[0]),
            "right": str(padding[1]),
            "bottom": str(padding[2]),
            "left": str(padding[3]),
            "isLinked": False,
        }
    if custom_css:
        s["custom_css"] = custom_css
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    if align_items:
        s["align_items"] = align_items
    return {
        "id": nid(),
        "elType": "column",
        "settings": s,
        "elements": elements,
    }


def section(
    columns: list[dict[str, Any]],
    *,
    layout: str = "boxed",
    stretch: bool = False,
    is_inner: bool = False,
    padding: tuple[int, int, int, int] | None = None,
    padding_tablet: tuple[int, int, int, int] | None = None,
    padding_mobile: tuple[int, int, int, int] | None = None,
    margin: tuple[int, int, int, int] | None = None,
    bg_color: str | None = None,
    bg_gradient: tuple[str, str, int] | None = None,
    bg_image_url: str | None = None,
    bg_image_id: int = 0,
    bg_overlay: str | None = None,
    content_width_px: int | None = None,
    custom_css: str | None = None,
    css_classes: str | None = None,
    min_height_vh: int | None = None,
    html_tag: str = "section",
) -> dict[str, Any]:
    s: dict[str, Any] = {"layout": layout, "html_tag": html_tag}
    if stretch:
        s["stretch_section"] = "section-stretched"
    if content_width_px is not None:
        s["content_width"] = {"unit": "px", "size": content_width_px}
    if padding:
        s["padding"] = {
            "unit": "px",
            "top": str(padding[0]),
            "right": str(padding[1]),
            "bottom": str(padding[2]),
            "left": str(padding[3]),
            "isLinked": False,
        }
    if padding_tablet:
        s["padding_tablet"] = {
            "unit": "px",
            "top": str(padding_tablet[0]),
            "right": str(padding_tablet[1]),
            "bottom": str(padding_tablet[2]),
            "left": str(padding_tablet[3]),
            "isLinked": False,
        }
    if padding_mobile:
        s["padding_mobile"] = {
            "unit": "px",
            "top": str(padding_mobile[0]),
            "right": str(padding_mobile[1]),
            "bottom": str(padding_mobile[2]),
            "left": str(padding_mobile[3]),
            "isLinked": False,
        }
    if margin:
        s["margin"] = {
            "unit": "px",
            "top": str(margin[0]),
            "right": str(margin[1]),
            "bottom": str(margin[2]),
            "left": str(margin[3]),
            "isLinked": False,
        }
    if bg_color:
        s["background_background"] = "classic"
        s["background_color"] = bg_color
    if bg_gradient:
        s["background_background"] = "gradient"
        s["background_color"] = bg_gradient[0]
        s["background_color_b"] = bg_gradient[1]
        s["background_gradient_type"] = "linear"
        s["background_gradient_angle"] = {"unit": "deg", "size": bg_gradient[2]}
    if bg_image_url:
        s["background_background"] = "classic"
        s["background_image"] = {"url": bg_image_url, "id": bg_image_id}
        s["background_position"] = "center center"
        s["background_size"] = "cover"
        s["background_repeat"] = "no-repeat"
    if bg_overlay:
        s["background_overlay_background"] = "classic"
        s["background_overlay_color"] = bg_overlay
        s["background_overlay_opacity"] = {"unit": "px", "size": 1}
    if min_height_vh is not None:
        s["height"] = "min-height"
        s["custom_height"] = {"unit": "vh", "size": min_height_vh}
    if custom_css:
        s["custom_css"] = custom_css
    if css_classes:
        s["css_classes"] = css_classes
        s["_element_classes"] = css_classes
    return {
        "id": nid(),
        "elType": "section",
        "settings": s,
        "elements": columns,
        "isInner": is_inner,
    }

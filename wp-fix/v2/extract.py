"""Extract individual <section> blocks from the prototype HTML.

The prototype's `<main>` contains a sequence of `<section>` elements with
`aria-label` attributes that uniquely identify them. We slice those out so
each becomes its own Elementor section + HTML widget.

We also slice the header (`<header>`), drawer (`<div class="e-drawer">`), and
footer (`<footer>`) — those become global page chrome.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import NamedTuple


class Block(NamedTuple):
    label: str  # short id used as the section's css class fragment
    html: str   # raw HTML for the block


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _find_main(html: str) -> str:
    m = re.search(r"<main>(.*?)</main>", html, re.S)
    if not m:
        raise ValueError("No <main>...</main> in prototype HTML")
    return m.group(1)


def _slice_top_level_blocks(main_html: str) -> list[Block]:
    """Walk the top-level children of <main> and return each as a Block.

    Top-level children are <section>, <aside>, or wrapper <div>/<section>
    elements with an aria-label or class we can use to label them.
    """
    blocks: list[Block] = []
    # Match top-level elements: section, aside, or div (must be directly under
    # main — we use a simple state machine since regex of nested HTML is fraught).
    i = 0
    n = len(main_html)
    while i < n:
        # skip whitespace / comments
        while i < n and main_html[i] in " \n\r\t":
            i += 1
        if i >= n:
            break
        if main_html.startswith("<!--", i):
            end = main_html.find("-->", i)
            if end == -1:
                break
            i = end + 3
            continue
        if main_html[i] != "<":
            i += 1
            continue
        # find tag name
        m = re.match(r"<([a-zA-Z0-9-]+)", main_html[i:])
        if not m:
            i += 1
            continue
        tag = m.group(1).lower()
        if tag in ("br", "hr", "img", "meta", "link"):
            close = main_html.find(">", i)
            if close == -1:
                break
            i = close + 1
            continue
        # find matching close tag
        end = _find_close(main_html, i, tag)
        if end == -1:
            i += 1
            continue
        block_html = main_html[i:end]
        label = _label_for(block_html)
        blocks.append(Block(label=label, html=block_html))
        i = end
    return blocks


def _find_close(html: str, start: int, tag: str) -> int:
    """Return index AFTER the matching </tag> for the element at start."""
    open_re = re.compile(rf"<{tag}\b", re.I)
    close_re = re.compile(rf"</{tag}\s*>", re.I)
    depth = 0
    i = start
    n = len(html)
    while i < n:
        om = open_re.search(html, i)
        cm = close_re.search(html, i)
        if not cm:
            return -1
        if om and om.start() < cm.start():
            depth += 1
            i = om.end()
        else:
            depth -= 1
            i = cm.end()
            if depth == 0:
                return i
    return -1


def _label_for(html: str) -> str:
    """Derive a short label from aria-label or class on the outermost element."""
    m = re.search(r'aria-label="([^"]+)"', html[:400])
    if m:
        return _slugify(m.group(1))
    m = re.search(r'class="([^"]+)"', html[:400])
    if m:
        first = m.group(1).split()[0]
        return _slugify(first)
    return "section"


def _slugify(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "section"


def extract_sections(prototype_filename: str) -> list[Block]:
    """Return the top-level main blocks for a prototype HTML page."""
    root = Path(__file__).resolve().parents[2] / "wp-adtv-new"
    html = _read(root / prototype_filename)
    main = _find_main(html)
    return _slice_top_level_blocks(main)


def extract_chrome(prototype_filename: str) -> tuple[str, str, str]:
    """Return (header_html, drawer_html, footer_html) from the prototype."""
    root = Path(__file__).resolve().parents[2] / "wp-adtv-new"
    html = _read(root / prototype_filename)

    header = _slice_first(html, "<header", "</header>")
    drawer = _slice_first(html, '<div class="e-drawer"', "</div>\n</div>")
    if not drawer:
        # fall back: just find the e-drawer block
        m = re.search(r'<div class="e-drawer"[\s\S]*?</div>\s*</div>', html)
        drawer = m.group(0) if m else ""
    footer = _slice_first(html, "<footer", "</footer>")
    return header, drawer, footer


def _slice_first(html: str, open_token: str, close_token: str) -> str:
    s = html.find(open_token)
    if s == -1:
        return ""
    e = html.find(close_token, s)
    if e == -1:
        return ""
    return html[s : e + len(close_token)]

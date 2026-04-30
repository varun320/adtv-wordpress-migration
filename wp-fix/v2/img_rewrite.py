"""Rewrite prototype `assets/img/<name>` paths to WordPress media library URLs.

The prototype references images at relative paths like `assets/img/host-tara.jpg`.
When that HTML is injected into an Elementor HTML widget on the live WordPress
install, those paths resolve to nonexistent URLs. This module rewrites them to
the real WP media library URLs (already populated from the original site).

Source of truth: `wp-export/media/_manifest.json`.

Mapping is built from the canonical filename in the WP src URL.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

WP_BASE = "https://1.josh.wpfarmpowered.com/adtv"
DEFAULT_PATH = "wp-content/uploads/2026/04"


# prototype_filename → WP media library filename (the original WP filename)
PROTOTYPE_TO_WP: dict[str, str] = {
    # Brand
    "ad-primary-blue.png":     "ad-primary-blue.png",
    "ad-primary-white.png":    "ad-primary-white.png",
    "as-seen-on-color.webp":   "as-seen-on-color-scaled.webp",
    "as-seen-on-white.webp":   "as-seen-on-white-scaled.webp",
    "og-image.jpg":            "og-image.jpg",

    # Hero / Founder
    "hero-bg.webp":            "hero-bg.webp",
    "craig-sewing.png":        "craig-sewing.png",
    "show-still.jpg":          "DSC00007-1-scaled.jpg",

    # Hosts
    "host-tara.jpg":           "Tara-Polley-headshot.jpg",
    "host-clint.jpg":          "Clint-Jordan-Headshot-2-2024-1.jpg",
    "host-diante.jpeg":        "DianteLawrenceHeadshot-scaled.jpeg",
    "host-james.jpg":          "James-Sanak-Scott-Palermo.download-scaled.jpg",
    "host-john.jpg":           "John-Brink.jpg",
    "host-karen.jpeg":         "KarenStoneheadshot.jpeg",
    "host-kim-aaron.jpg":      "Kim-Aaron-Braunstein-scaled.jpg",
    "host-lloyd.jpg":          "LloydFox42023Headshot-9-scaled.jpg",
    "host-rhonda.png":         "Rhonda-Gailey-Headshot-1.png",

    # Featured personalities
    "featured-grant.png":      "grant-cardone.png",
    "featured-ryan.webp":      "ryan-serhant.webp",
    "featured-shannon.jpg":    "shannon-gillette.jpg",
    "featured-barry.png":      "barry-habib.png",
    "featured-tom.jpg":        "tom-ferry.jpg",
}


def _wp_url(filename: str) -> str:
    return f"{WP_BASE}/{DEFAULT_PATH}/{filename}"


def rewrite_html(html: str) -> str:
    """Replace every `assets/img/<name>` reference with the WP media URL."""
    def repl(m: re.Match[str]) -> str:
        proto_name = m.group(1)
        wp_name = PROTOTYPE_TO_WP.get(proto_name)
        if not wp_name:
            # leave untouched if we don't have a mapping; surfaces a clear 404
            return m.group(0)
        return _wp_url(wp_name)
    return re.sub(r'assets/img/([A-Za-z0-9._-]+)', repl, html)


def verify_mappings() -> list[str]:
    """Return any prototype-image filenames present in `wp-adtv-new/assets/img/`
    that are NOT in the rewrite table. Useful as a build-time check."""
    img_dir = Path(__file__).resolve().parents[2] / "wp-adtv-new" / "assets" / "img"
    on_disk = {p.name for p in img_dir.iterdir() if p.is_file()}
    missing = sorted(on_disk - set(PROTOTYPE_TO_WP.keys()))
    return missing

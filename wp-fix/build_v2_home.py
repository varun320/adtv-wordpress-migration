"""Phase 2 — Native-Elementor builder for the new Home page.

Reads the prototype `wp-adtv-new/index.html` semantically and emits an
`_elementor_data` array where each section is composed of native Elementor
widgets (heading, text-editor, button, image, accordion). Bespoke layouts
(marquee strip, scroll-snap episode carousel, decorative letter overlays) fall
back to single `html` widgets — but the editable copy and CTAs around them are
always native, so a content editor can change text/images/links inside the
Elementor UI without touching HTML.

The full prototype CSS is concatenated and emitted alongside the JSON. The
deploy step injects it into the page's Elementor "Custom CSS" so the prototype
classes (`.e-hero`, `.e-splitter`, etc.) take effect on the live page.

Output:
  wp-fix/v2_pages/v2_home.elementor.json
  wp-fix/v2_pages/v2_home.custom_css.css
"""
from __future__ import annotations

import json
import os
from typing import Any

from v2 import css_inject
from v2.img_rewrite import _wp_url, PROTOTYPE_TO_WP
from v2.native import (
    PRIMARY,
    PRIMARY_DARK,
    DARK_TEXT,
    MUTED_TEXT,
    WHITE,
    accordion_widget,
    button,
    column,
    heading,
    html_widget,
    image_widget,
    section,
    text_editor,
)

OUT_DIR = os.path.join(os.path.dirname(__file__), "v2_pages")
OUT_JSON = os.path.join(OUT_DIR, "v2_home.elementor.json")
OUT_CSS = os.path.join(OUT_DIR, "v2_home.custom_css.css")


def img(prototype_filename: str) -> str:
    """Map a prototype `assets/img/foo.jpg` filename to its live WP URL."""
    wp = PROTOTYPE_TO_WP.get(prototype_filename, prototype_filename)
    return _wp_url(wp)


# ────────────────────────── chrome (header/drawer/footer) ──────────────────────────
# Header + drawer + footer are visual chrome — kept as html widgets because the
# layout (logo + nav + CTA in a single row, mobile drawer) doesn't decompose
# usefully into native widgets that an editor would manipulate.

HEADER_HTML = """
<header class="e-header" data-e-header>
  <div class="container e-header__inner">
    <a href="/adtv/" class="e-header__brand" aria-label="American Dream Media — Home">
      <span>AMERICAN&nbsp;DREAM</span>
      <span class="e-header__brand-mark">MEDIA</span>
    </a>
    <nav class="e-header__nav" aria-label="Main">
      <a href="/adtv/" class="is-active">Home</a>
      <a href="/adtv/media-ai/">Media AI</a>
      <a href="/adtv/learn-more/">Learn More</a>
    </nav>
    <a href="/adtv/media-ai/" class="btn btn--primary btn--sm e-header__cta">Join MediaAI</a>
    <button type="button" class="e-header__burger" aria-label="Open menu" data-e-drawer-open>
      <span></span>
    </button>
  </div>
</header>

<div class="e-drawer" data-e-drawer aria-hidden="true">
  <div class="e-drawer__panel">
    <button type="button" class="e-drawer__close" aria-label="Close menu" data-e-drawer-close>×</button>
    <nav class="e-drawer__nav" aria-label="Mobile main">
      <a href="/adtv/">Home</a>
      <a href="/adtv/media-ai/">Media AI</a>
      <a href="/adtv/learn-more/">Learn More About American Dream Media</a>
    </nav>
    <a href="/adtv/media-ai/" class="btn btn--primary e-drawer__cta">Join MediaAI</a>
  </div>
</div>
"""


FOOTER_HTML = """
<footer class="e-footer">
  <div class="container">
    <div class="e-footer__top">
      <div>
        <div class="e-footer__brand">
          <span class="e-footer__brand-line">American Dream</span>
          <span class="e-footer__brand-line e-footer__brand-line--accent">Media</span>
        </div>
        <p class="e-footer__tagline">
          The production house behind a national network of real-estate-led shows.
          Media + Marketing + AI + Real Estate.
        </p>
        <div class="e-footer__social" aria-label="Social">
          <a href="#" aria-label="Instagram"><span style="font-family:var(--font-display);font-size:0.95rem;">IG</span></a>
          <a href="#" aria-label="LinkedIn"><span style="font-family:var(--font-display);font-size:0.95rem;">IN</span></a>
          <a href="#" aria-label="YouTube"><span style="font-family:var(--font-display);font-size:0.95rem;">YT</span></a>
        </div>
      </div>
      <div class="e-footer__group">
        <h4>Pages</h4>
        <ul>
          <li><a href="/adtv/">Home</a></li>
          <li><a href="/adtv/media-ai/">Media AI</a></li>
          <li><a href="/adtv/learn-more/">Learn More About ADM</a></li>
        </ul>
      </div>
      <div class="e-footer__group">
        <h4>Watch</h4>
        <ul>
          <li><a href="#">YouTube</a></li>
          <li><a href="#">Roku</a></li>
          <li><a href="#">Fire TV</a></li>
          <li><a href="#">Samsung TV</a></li>
        </ul>
      </div>
      <div class="e-footer__group">
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:hello@americandreammedia.ai">hello@americandreammedia.ai</a></li>
          <li><a href="#">Press inquiries</a></li>
          <li><a href="#">Careers</a></li>
        </ul>
      </div>
    </div>
    <div class="e-footer__bottom">
      <span>&copy; 2026 American Dream Media. All rights reserved.</span>
      <ul class="e-footer__legal">
        <li><a href="#">Privacy</a></li>
        <li><a href="#">Terms</a></li>
        <li><a href="#">Cookies</a></li>
      </ul>
    </div>
  </div>
</footer>
"""


def chrome_section(html: str, css_class: str) -> dict[str, Any]:
    """Wrap chrome HTML in a stretched section with one html widget."""
    return section(
        [column([html_widget(html)], size=100)],
        layout="full_width",
        stretch=True,
        css_classes=css_class,
    )


# ────────────────────────── 1. HERO (immersive) ──────────────────────────


def hero_section() -> dict[str, Any]:
    """Full-bleed immersive hero. Editable: eyebrow, headline lines, lead,
    two CTAs, meta line, sidecard heading + bullets."""
    eyebrow = text_editor(
        '<span class="t-eyebrow e-hero__eyebrow">American Dream Media · Est. 2018</span>',
        css_classes="e-hero__eyebrow-wrap",
    )
    headline = heading(
        "Where local <span class=\"t-display--accent\">real&nbsp;estate</span> meets national TV.",
        header_size="h1",
        css_classes="e-hero__headline t-display",
    )
    lead = text_editor(
        "<p>We&rsquo;re the production house behind a national network of "
        "real-estate-led television. Top-performing agents go on air. Everyone "
        "else builds the brand first &mdash; on the same playbook, at a fraction "
        "of the cost.</p>",
        css_classes="e-hero__lead",
    )
    primary_cta = button(
        "Join MediaAI",
        "/adtv/media-ai/",
        size="lg",
        css_classes="btn btn--primary btn--lg",
    )
    ghost_cta = button(
        "Learn More About ADM",
        "/adtv/learn-more/",
        size="lg",
        primary=False,
        bg="transparent",
        color=WHITE,
        border_color=WHITE,
        border_width_px=2,
        css_classes="btn btn--ghost-light btn--lg",
    )
    meta = text_editor(
        '<div class="e-hero__meta">'
        "<span><strong>1,200+</strong> hosts on the network</span>"
        '<span class="e-hero__meta-divider"></span>'
        "<span>Aired on <strong>300+ platforms</strong></span>"
        "</div>",
        css_classes="e-hero__meta-wrap",
    )

    copy_col = column(
        [eyebrow, headline, lead, primary_cta, ghost_cta, meta],
        size=66,
        css_classes="e-hero__copy",
    )

    sidecard_heading = heading(
        "On Air Since 2010",
        header_size="h4",
        css_classes="e-hero__sidecard-title",
    )
    sidecard_list = text_editor(
        "<ul>"
        "<li>14 years of national production</li>"
        "<li>200+ active markets</li>"
        "<li>Emmy-featured programming</li>"
        "<li>Telly Award winner</li>"
        "</ul>",
        css_classes="e-hero__sidecard-list",
    )
    sidecard_col = column(
        [sidecard_heading, sidecard_list],
        size=34,
        css_classes="e-hero__sidecard",
    )

    return section(
        [copy_col, sidecard_col],
        layout="full_width",
        stretch=True,
        bg_image_url=img("hero-bg.webp"),
        bg_overlay="rgba(2,14,26,0.70)",
        min_height_vh=88,
        css_classes="e-hero e-hero--immersive",
        html_tag="section",
    )


# ────────────────────────── 2. CREDIBILITY BAR ──────────────────────────


def credibility_section() -> dict[str, Any]:
    """Awards strip + small network logo strip. Editable as one rich text
    block — the inline layout is purely visual chrome."""
    body = html_widget(
        '<div class="e-credibility__inner">'
        '<div class="e-credibility__awards">'
        '<span class="e-credibility__award">Emmy-Featured</span>'
        '<span class="e-credibility__award">Telly Award</span>'
        '<span class="e-credibility__award">14+ Years On Air</span>'
        "</div>"
        '<div class="e-credibility__rule" aria-hidden="true"></div>'
        '<div class="e-credibility__networks">'
        '<a href="#" class="e-credibility__network">YouTube</a>'
        '<a href="#" class="e-credibility__network">Roku</a>'
        '<a href="#" class="e-credibility__network">Fire&nbsp;TV</a>'
        '<a href="#" class="e-credibility__network">Samsung</a>'
        '<a href="#" class="e-credibility__network">Tubi</a>'
        '<a href="#" class="e-credibility__network">Bloomberg</a>'
        "</div>"
        "</div>",
    )
    return section(
        [column([body], size=100)],
        layout="boxed",
        css_classes="e-credibility",
        html_tag="aside",
    )


# ────────────────────────── 3. AUDIENCE SPLITTER ──────────────────────────


def section_head(eyebrow: str, headline_html: str, lead: str | None = None,
                 align: str = "center") -> list[dict[str, Any]]:
    """Reusable eyebrow + h2 + lead block used at the top of most sections."""
    classes = "section__head" + (" section__head--left" if align == "left" else "")
    items = [
        text_editor(f'<span class="t-eyebrow">{eyebrow}</span>', css_classes=f"{classes}-eyebrow"),
        heading(headline_html, header_size="h2", css_classes=f"{classes}-h"),
    ]
    if lead:
        items.append(text_editor(f'<p class="t-lead">{lead}</p>', css_classes=f"{classes}-lead"))
    return items


def splitter_section() -> dict[str, Any]:
    """Two-card splitter (Media AI vs On-Air Network)."""
    head_col = column(
        section_head(
            "Two paths",
            "One network.<br>Two ways in.",
            "Build your brand on your own with Media AI &mdash; or have a "
            "conversation about the host network. Both paths run on the same playbook.",
        ),
        size=100,
        css_classes="section__head-wrap",
    )

    # Card A — Media AI (light surface)
    card_a = column(
        [
            html_widget('<span class="e-splitter__num" aria-hidden="true">A</span>'),
            text_editor(
                '<span class="t-eyebrow">For solo agents</span>',
                css_classes="e-splitter__eyebrow",
            ),
            heading("Media AI<br>Membership", header_size="h3",
                    css_classes="e-splitter__title"),
            text_editor(
                "<p>Marketing training, weekly coaching, and the community of "
                "1,200+ hosts. Cancel any time. $99/month.</p>",
                css_classes="e-splitter__lead",
            ),
            button("Join MediaAI", "/adtv/media-ai/",
                   css_classes="btn btn--primary"),
        ],
        size=50,
        css_classes="e-splitter__card",
    )

    # Card B — On-Air Network (ink surface)
    card_b = column(
        [
            html_widget('<span class="e-splitter__num" aria-hidden="true">B</span>'),
            text_editor(
                '<span class="t-eyebrow">For top performers</span>',
                css_classes="e-splitter__eyebrow",
            ),
            heading("American Dream<br>Network", header_size="h3",
                    css_classes="e-splitter__title"),
            text_editor(
                "<p>National TV exposure for top-performing real estate "
                "professionals. Selective, by conversation. Book a discovery call.</p>",
                css_classes="e-splitter__lead",
            ),
            button("Learn More About ADM", "/adtv/learn-more/",
                   primary=False,
                   bg="transparent", color=WHITE,
                   border_color=WHITE, border_width_px=2,
                   css_classes="btn btn--ghost-light"),
        ],
        size=50,
        css_classes="e-splitter__card e-splitter__card--ink",
    )

    head_section = section([head_col], is_inner=True, layout="boxed",
                           css_classes="section__head-row")
    cards_section = section([card_a, card_b], is_inner=True, layout="boxed",
                            css_classes="e-splitter")

    return section(
        [column([head_section, cards_section], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--splitter",
    )


# ────────────────────────── 4. STATS BAR ──────────────────────────


def stat_column(value: str, suffix: str, label: str) -> dict[str, Any]:
    return column(
        [
            html_widget(
                f'<span class="e-stat__value">{value}'
                f'<span class="e-stat__value-suffix">{suffix}</span></span>'
                f'<span class="e-stat__label">{label}</span>'
            ),
        ],
        size=25,
        css_classes="e-stat",
    )


def stats_section() -> dict[str, Any]:
    cols = [
        stat_column("1,200", "+", "Hosts"),
        stat_column("200", "+", "Markets"),
        stat_column("300", "+", "Streaming Platforms"),
        stat_column("14", "yr", "On Air"),
    ]
    return section(
        cols,
        layout="boxed",
        padding=(40, 0, 40, 0),
        css_classes="section e-stats-wrap",
    )


# ────────────────────────── 5. EDITORIAL MARQUEE ──────────────────────────


def marquee_section() -> dict[str, Any]:
    """Animated infinite-scroll strip — purely decorative, html widget."""
    item_html = (
        '<span class="e-marquee__item">'
        '<span>Media</span><span class="e-marquee__dot"></span>'
        '<span>Marketing</span><span class="e-marquee__dot"></span>'
        '<span class="e-marquee__accent">AI</span><span class="e-marquee__dot"></span>'
        '<span>Real Estate</span><span class="e-marquee__dot"></span>'
        '<span class="e-marquee__accent">National TV</span><span class="e-marquee__dot"></span>'
        "</span>"
    )
    marquee_html = (
        '<div class="e-marquee" aria-hidden="true">'
        '<div class="e-marquee__track">'
        f"{item_html}{item_html}"
        "</div>"
        "</div>"
    )
    return section(
        [column([html_widget(marquee_html)], size=100)],
        layout="full_width",
        stretch=True,
        css_classes="e-marquee-wrap",
    )


# ────────────────────────── 6. EPISODE CLIPS GRID ──────────────────────────


def clip_card_column(clip_title: str, meta: str, image_url: str,
                     watch_url: str = "#") -> dict[str, Any]:
    """One floating-card clip tile (3-up grid)."""
    return column(
        [
            image_widget(image_url, alt=clip_title, link_url=watch_url,
                         css_classes="e-floating-card__media"),
            heading(clip_title, header_size="h3", link_url=watch_url,
                    css_classes="e-floating-card__title"),
            text_editor(f'<span class="e-floating-card__meta">{meta}</span>',
                        css_classes="e-floating-card__meta-wrap"),
        ],
        size=33,
        css_classes="e-floating-card e-floating-card--clip",
    )


def clips_grid_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "Inside the Network",
            "Stories from the field.",
            "Three minutes inside a market. Real agents. Real neighborhoods. "
            "Prestige production end-to-end.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True, css_classes="section__head-row")

    clips = [
        ("Phoenix Skyline", "Season 7 · 4 min", img("show-still.jpg")),
        ("Naples Coastline", "Season 7 · 5 min", img("host-tara.jpg")),
        ("Atlanta Stories", "Season 6 · 4 min", img("host-john.jpg")),
        ("Austin Series", "Season 6 · 5 min", img("host-karen.jpeg")),
        ("Grand Rapids", "Season 5 · 4 min", img("host-rhonda.png")),
        ("San Diego Coast", "Season 5 · 4 min", img("host-clint.jpg")),
    ]
    # 6 cards in a 3-column grid → split into two inner sections of 3 cols each
    row1 = section([clip_card_column(*c) for c in clips[:3]],
                   is_inner=True, css_classes="grid grid--3")
    row2 = section([clip_card_column(*c) for c in clips[3:]],
                   is_inner=True, css_classes="grid grid--3")

    return section(
        [column([head_inner, row1, row2], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--clips",
    )


# ────────────────────────── 7. AUTHORITY PROMO ──────────────────────────


def promo_section() -> dict[str, Any]:
    copy_col = column(
        [
            text_editor(
                '<span class="t-eyebrow e-promo__eyebrow">For Real Estate Professionals</span>',
                css_classes="e-promo__eyebrow-wrap",
            ),
            heading("Become the authority<br>in your market.",
                    header_size="h2", css_classes="e-promo__headline"),
            text_editor(
                "<p>See how local agents become recognizable market authorities "
                "on national TV. Watch an episode first &mdash; if the network "
                "feels like the right fit, learn more about how our hosts joined.</p>",
                css_classes="e-promo__lead",
            ),
            button("Watch the Show", "#", css_classes="btn btn--primary"),
            button("Explore the Host Program", "/adtv/learn-more/",
                   primary=False, bg="transparent", color=PRIMARY,
                   border_color=PRIMARY, border_width_px=2,
                   css_classes="btn btn--ghost"),
        ],
        size=55,
        css_classes="e-promo__copy",
    )
    visual_col = column(
        [
            image_widget(img("show-still.jpg"),
                         alt="Behind the scenes — American Dream TV episode",
                         css_classes="e-promo__visual-img"),
        ],
        size=45,
        css_classes="e-promo__visual",
    )
    inner = section([copy_col, visual_col], is_inner=True, css_classes="e-promo__inner")
    return section(
        [column([inner], size=100, css_classes="e-promo")],
        layout="boxed",
        padding=(60, 0, 60, 0),
        css_classes="section section--tight",
    )


# ────────────────────────── 8. WATCH ON (platform tiles) ──────────────────────────


def platform_tile(label: str, url: str = "#", pending: bool = False) -> dict[str, Any]:
    css = "e-platform-tile" + (" e-platform-tile--pending" if pending else "")
    return column(
        [
            heading(label, header_size="h4", link_url=url,
                    css_classes="e-platform-tile__label"),
        ],
        size=16,  # 6 tiles per row
        size_tablet=33,
        size_mobile=50,
        css_classes=css,
    )


def watch_on_section() -> dict[str, Any]:
    head_col = column(
        section_head("Watch On", "The shows on every screen<br>that matters."),
        size=100,
    )
    head_inner = section([head_col], is_inner=True, css_classes="section__head-row")
    tiles = [
        platform_tile("YouTube"),
        platform_tile("Roku"),
        platform_tile("Fire&nbsp;TV"),
        platform_tile("Samsung"),
        platform_tile("Tubi", pending=True),
        platform_tile("Bloomberg", pending=True),
    ]
    grid = section(tiles, is_inner=True, css_classes="e-platform-grid")
    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F8FAFB",
        css_classes="section section--elevated",
    )


# ────────────────────────── 9. RECENT EPISODES (carousel) ──────────────────────────


def recent_episodes_section() -> dict[str, Any]:
    """Horizontal scroll-snap carousel — bespoke layout, kept as html_widget.
    Editable header (h2 + view-all link) lives as native widgets above it."""

    header_col = column(
        [
            heading("Recent Episodes", header_size="h2",
                    css_classes="e-episode-grid__h"),
            text_editor(
                '<a href="#" class="e-episode-grid__view-all">View All Episodes</a>',
                css_classes="e-episode-grid__view-all-wrap",
            ),
        ],
        size=100,
        css_classes="e-episode-grid__header-wrap",
    )

    episodes = [
        ("S12 E4", "Season 12", "Phoenix: Building Community Through Real Estate", "Mar 2026"),
        ("S12 E3", "Season 12", "Austin: The Rise of Local Media Leaders", "Feb 2026"),
        ("S12 E2", "Season 12", "Miami: Luxury Living &amp; Neighborhood Stories", "Feb 2026"),
        ("S12 E1", "Season 12", "Denver: Mountain Markets &amp; Modern Living", "Jan 2026"),
        ("S11 E12", "Season 11", "Nashville: Music City Real Estate", "Dec 2025"),
        ("S11 E11", "Season 11", "San Diego: Coastal Living &amp; Community", "Nov 2025"),
        ("S11 E10", "Season 11", "Atlanta: Growth, Culture &amp; the New South", "Oct 2025"),
    ]
    cards_html = "".join(
        f'<a href="#" class="e-episode-card">'
        f'<div class="e-episode-card__thumb">'
        f'<span class="e-episode-card__thumb-label">{label}</span>'
        f'<div class="e-episode-card__play"><div class="e-episode-card__play-icon"></div></div>'
        f"</div>"
        f'<div class="e-episode-card__body">'
        f'<p class="e-episode-card__season">{season}</p>'
        f'<p class="e-episode-card__title">{title}</p>'
        f'<p class="e-episode-card__meta">{date}</p>'
        f"</div>"
        f"</a>"
        for label, season, title, date in episodes
    )
    carousel_html = (
        '<div class="e-episode-grid__carousel">'
        f"{cards_html}"
        "</div>"
    )
    carousel_col = column([html_widget(carousel_html)], size=100,
                          css_classes="e-episode-grid__carousel-wrap")

    return section(
        [column([header_col, carousel_col], size=100, css_classes="e-episode-grid")],
        layout="boxed",
        padding=(60, 0, 80, 0),
        css_classes="section section--episodes",
    )


# ────────────────────────── 10. FEATURED HOSTS ──────────────────────────


def host_tile(name: str, market: str, image_url: str) -> dict[str, Any]:
    return column(
        [
            image_widget(image_url, alt=name, css_classes="e-host__img"),
            heading(name, header_size="h4", css_classes="e-host__name"),
            text_editor(f'<span class="e-host__market">{market}</span>',
                        css_classes="e-host__market-wrap"),
        ],
        size=25,
        size_tablet=50,
        size_mobile=50,
        css_classes="e-host",
    )


def hosts_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "The Network",
            "Hosts on the field.",
            "A national bench of top-performing real-estate professionals "
            "&mdash; each running a market, each on air.",
            align="left",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True, css_classes="section__head-row")

    hosts = [
        ("Tara Polley", "Phoenix · Arizona", img("host-tara.jpg")),
        ("Clint Jordan", "Naples · Florida", img("host-clint.jpg")),
        ("Diante Lawrence", "Atlanta · Georgia", img("host-diante.jpeg")),
        ("John Brink", "Grand Rapids · Michigan", img("host-john.jpg")),
        ("Karen Stone", "Austin · Texas", img("host-karen.jpeg")),
        ("Kim &amp; Aaron Braunstein", "San Diego · California", img("host-kim-aaron.jpg")),
        ("Lloyd Fox", "Charleston · South Carolina", img("host-lloyd.jpg")),
        ("Rhonda Gailey", "Nashville · Tennessee", img("host-rhonda.png")),
    ]
    # 8 hosts × 25% width forces a 4×2 wrap automatically
    grid = section([host_tile(*h) for h in hosts],
                   is_inner=True, css_classes="e-host-grid")

    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--hosts",
    )


# ────────────────────────── 11. FOUNDER ──────────────────────────


def founder_section() -> dict[str, Any]:
    visual_col = column(
        [
            image_widget(img("craig-sewing.png"),
                         alt="Craig Sewing — founder, American Dream Media",
                         css_classes="e-founder__visual-img"),
            html_widget('<span class="e-founder__visual-tag">Founder · On Air</span>'),
        ],
        size=42,
        css_classes="e-founder__visual",
    )
    copy_col = column(
        [
            text_editor(
                '<span class="t-eyebrow e-founder__eyebrow">A note from Craig</span>',
                css_classes="e-founder__eyebrow-wrap",
            ),
            heading("Built by a real-estate guy<br>who got into media.",
                    header_size="h2", css_classes="e-founder__h"),
            text_editor(
                '<p class="t-lead">Craig started in real estate. Spent the next '
                "decade watching technically excellent agents stay invisible in "
                "their own markets because nobody had taught them to tell their "
                "story at the standard the work deserved. American Dream Media "
                "is what he built to close that gap &mdash; production-house-grade "
                "storytelling, on television, for the agents doing the work locally.</p>",
                css_classes="e-founder__lead",
            ),
            text_editor(
                "<p>Fourteen years and 1,200+ hosts later, the same playbook the "
                "network runs on is now available without the camera too. That "
                "program is Media AI. Same training. Same coaching. Same community. "
                "A fraction of the cost.</p>",
                css_classes="e-founder__body",
            ),
            html_widget(
                '<div class="e-founder__signature">'
                "&ldquo;You can&rsquo;t gain market share without being a great marketer.&rdquo;"
                '<br><span class="t-eyebrow" style="margin-top:var(--space-sm);display:inline-block;">'
                "Craig Sewing &mdash; Founder, American Dream Media</span>"
                "</div>"
            ),
        ],
        size=58,
        css_classes="e-founder__copy",
    )
    inner = section([visual_col, copy_col], is_inner=True, css_classes="e-founder")
    return section(
        [column([inner], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--soft",
    )


# ────────────────────────── 12. TESTIMONIALS ──────────────────────────


def testimonial_card(quote: str, name: str, location: str, avatar_url: str) -> dict[str, Any]:
    return column(
        [
            html_widget('<span class="e-testimonial__mark" aria-hidden="true">&ldquo;</span>'),
            text_editor(f'<p class="e-testimonial__quote">{quote}</p>',
                        css_classes="e-testimonial__quote-wrap"),
            image_widget(avatar_url, alt=name, css_classes="e-testimonial__avatar"),
            heading(name, header_size="h4", css_classes="e-testimonial__name"),
            text_editor(f"<span>{location}</span>",
                        css_classes="e-testimonial__loc"),
        ],
        size=33,
        css_classes="e-testimonial",
    )


def testimonials_section() -> dict[str, Any]:
    head_col = column(
        section_head("Voices from the Network", "Hosts on the experience.",
                     align="left"),
        size=100,
    )
    head_inner = section([head_col], is_inner=True, css_classes="section__head-row")

    testimonials = [
        ("National TV did something a thousand listing photos couldn&rsquo;t. People in my market introduce me by my segment now. The brand walks into the room before I do.",
         "Tara Polley", "Phoenix, AZ", img("host-tara.jpg")),
        ("The crew shows up like they&rsquo;re shooting a network premiere. No corner-cutting. The footage we get back from a single shoot day works for years.",
         "John Brink", "Grand Rapids, MI", img("host-john.jpg")),
        ("The network of hosts is the under-the-radar value. Twelve hundred agents who&rsquo;ve already solved the brand problem. I borrow more from them each month than I ever did from any course.",
         "Karen Stone", "Austin, TX", img("host-karen.jpeg")),
    ]
    grid = section([testimonial_card(*t) for t in testimonials],
                   is_inner=True, css_classes="e-testimonials")

    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--testimonials",
    )


# ────────────────────────── 13. FAQ ──────────────────────────


def faq_section() -> dict[str, Any]:
    head_col = column(
        section_head("Common Questions", "Before you ask."),
        size=100,
    )
    head_inner = section([head_col], is_inner=True, css_classes="section__head-row")

    items = [
        ("What are the American Dream shows?",
         "<p>We&rsquo;re a production house running multiple real-estate-led shows "
         "across broadcast, cable, and streaming. Each show is hosted by "
         "top-performing local agents who tell the story of their market &mdash; "
         "the neighborhoods, the people, the trajectory. We&rsquo;ve been on air "
         "for fourteen years.</p>"),
        ("What is Media AI?",
         "<p>Media AI is our membership program for solo agents who want the brand "
         "without the camera &mdash; yet. For $99 a month you get the same marketing "
         "playbook, weekly coaching, content templates, and community of 1,200+ "
         "hosts and members that the network runs on. Cancel any time.</p>"),
        ("How do agents join the on-air network?",
         "<p>By conversation, not application. We invite top-performing agents to "
         "book a discovery call where we walk through the network, the markets we&rsquo;re "
         'currently expanding into, and whether a show in your market makes sense. '
         'Start with <a href="/adtv/learn-more/">Learn More About American Dream Media</a>.</p>'),
        ("Where do the shows air?",
         "<p>Confirmed national distribution: YouTube, Roku, Fire TV, and Samsung TV. "
         "Tubi and Bloomberg distribution is currently being verified ahead of the "
         "next season. Episodes also reach hosts&rsquo; local broadcast affiliates "
         "depending on market.</p>"),
        ("What does it cost?",
         "<p>Media AI membership is $99 per month. The on-air host network is "
         "invitation-based and structured separately &mdash; the right place to "
         "start that conversation is the discovery call.</p>"),
    ]
    accordion = accordion_widget(items, css_classes="e-faq")

    return section(
        [column([head_inner, accordion], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--band",
    )


# ────────────────────────── 14. BOTTOM CTA BAND ──────────────────────────


def bottom_cta_section() -> dict[str, Any]:
    inner = column(
        [
            text_editor(
                '<span class="t-eyebrow e-promo__eyebrow">Two ways in</span>',
                css_classes="e-promo__eyebrow-wrap",
            ),
            heading("Start where you are.", header_size="h2",
                    color=WHITE, css_classes="e-promo__headline"),
            text_editor(
                '<p class="e-promo__lead" style="color:rgba(255,255,255,0.78);">'
                "Build your brand with Media AI for $99/month. Or learn how the host "
                "network grew its national footprint &mdash; by invitation, by conversation."
                "</p>",
                css_classes="e-promo__lead-wrap",
            ),
            button("Join MediaAI", "/adtv/media-ai/",
                   size="lg", css_classes="btn btn--primary btn--lg"),
            button("Learn More About American Dream Media", "/adtv/learn-more/",
                   size="lg", primary=False,
                   bg="transparent", color=WHITE,
                   border_color=WHITE, border_width_px=2,
                   css_classes="btn btn--ghost-light btn--lg"),
        ],
        size=100,
        css_classes="e-promo__inner",
    )
    return section(
        [inner],
        layout="boxed",
        stretch=True,
        padding=(80, 0, 80, 0),
        bg_color=PRIMARY_DARK,
        css_classes="e-promo e-promo--ink e-promo--cta-band",
    )


# ────────────────────────── compose ──────────────────────────


def build() -> tuple[list[dict[str, Any]], str]:
    elementor: list[dict[str, Any]] = [
        chrome_section(HEADER_HTML, "e-page-chrome e-page-chrome--top"),
        hero_section(),
        credibility_section(),
        splitter_section(),
        stats_section(),
        marquee_section(),
        clips_grid_section(),
        promo_section(),
        watch_on_section(),
        recent_episodes_section(),
        hosts_section(),
        founder_section(),
        testimonials_section(),
        faq_section(),
        bottom_cta_section(),
        chrome_section(FOOTER_HTML, "e-page-chrome e-page-chrome--bottom"),
    ]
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

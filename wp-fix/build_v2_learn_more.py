"""Phase 2 — Native-Elementor builder for the Learn More page.

Mirrors `wp-adtv-new/learn-more.html` with native widgets so headlines, body
copy, CTAs, images, and FAQ Q/A are all editable inside the Elementor UI.
Bespoke layouts (ROI calculator, dark timeline, markets grid, booking widget
placeholder) keep their visual chrome via small html widgets, with editable
copy still pulled out as native widgets where it makes sense.

Output:
  wp-fix/v2_pages/v2_learn_more.elementor.json
  wp-fix/v2_pages/v2_learn_more.custom_css.css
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
    INK_BG,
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
OUT_JSON = os.path.join(OUT_DIR, "v2_learn_more.elementor.json")
OUT_CSS = os.path.join(OUT_DIR, "v2_learn_more.custom_css.css")


def img(name: str) -> str:
    wp = PROTOTYPE_TO_WP.get(name, name)
    return _wp_url(wp)


# ────────────────────────── chrome ──────────────────────────

HEADER_HTML = """
<header class="e-header" data-e-header>
  <div class="container e-header__inner">
    <a href="/adtv/" class="e-header__brand" aria-label="American Dream Media — Home">
      <span>AMERICAN&nbsp;DREAM</span>
      <span class="e-header__brand-mark">MEDIA</span>
    </a>
    <nav class="e-header__nav" aria-label="Main">
      <a href="/adtv/">Home</a>
      <a href="/adtv/media-ai/">Media AI</a>
      <a href="/adtv/learn-more/" class="is-active">Learn More</a>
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
    return section(
        [column([html_widget(html)], size=100)],
        layout="full_width",
        stretch=True,
        css_classes=css_class,
    )


# ────────────────────────── shared helpers ──────────────────────────


def section_head(eyebrow: str, headline_html: str, lead: str | None = None,
                 align: str = "center") -> list[dict[str, Any]]:
    classes = "section__head" + (" section__head--left" if align == "left" else "")
    items = [
        text_editor(f'<span class="t-eyebrow">{eyebrow}</span>',
                    css_classes=f"{classes}-eyebrow"),
        heading(headline_html, header_size="h2", css_classes=f"{classes}-h"),
    ]
    if lead:
        items.append(text_editor(f'<p class="t-lead">{lead}</p>',
                                 css_classes=f"{classes}-lead"))
    return items


# ────────────────────────── 1. HERO (immersive) ──────────────────────────


def hero_section() -> dict[str, Any]:
    eyebrow = text_editor(
        '<span class="t-eyebrow e-hero__eyebrow">A national network · By conversation</span>',
        css_classes="e-hero__eyebrow-wrap",
    )
    headline = heading(
        'See how the network of top-performing <span class="t-display--accent">agents</span> grew their markets.',
        header_size="h1",
        css_classes="e-hero__headline",
    )
    lead = text_editor(
        "<p>American Dream Media is a production house running real-estate-led "
        "television for a selective national network of agents. The network grew "
        "by conversation, not application &mdash; and the conversation starts with "
        "a single call.</p>",
        css_classes="e-hero__lead",
    )
    primary_cta = button(
        "Book a Discovery Call", "#book", size="lg",
        css_classes="btn btn--primary btn--lg",
    )
    meta = text_editor(
        '<div class="e-hero__meta">'
        "<span><strong>1,200+</strong> agents on the network</span>"
        '<span class="e-hero__meta-divider"></span>'
        "<span><strong>14 years</strong> on air</span>"
        "</div>",
        css_classes="e-hero__meta-wrap",
    )
    copy_col = column(
        [eyebrow, headline, lead, primary_cta, meta],
        size=66, css_classes="e-hero__copy",
    )

    sidecard_heading = heading(
        "What the call covers", header_size="h4",
        css_classes="e-hero__sidecard-title",
    )
    sidecard_list = text_editor(
        "<ul>"
        "<li>Your market &amp; current competition</li>"
        "<li>How a show would be structured</li>"
        "<li>Distribution &amp; reach breakdown</li>"
        "<li>Real numbers from adjacent markets</li>"
        "</ul>",
        css_classes="e-hero__sidecard-list",
    )
    sidecard_col = column(
        [sidecard_heading, sidecard_list],
        size=34, css_classes="e-hero__sidecard",
    )

    return section(
        [copy_col, sidecard_col],
        layout="full_width",
        stretch=True,
        bg_image_url=img("hero-bg.webp"),
        bg_overlay="rgba(2,14,26,0.70)",
        min_height_vh=88,
        css_classes="e-hero e-hero--immersive",
    )


# ────────────────────────── 2. CREDIBILITY BAR ──────────────────────────


def credibility_section() -> dict[str, Any]:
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


# ────────────────────────── 3. HOST OUTCOME STATS ──────────────────────────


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
        stat_column("8", "+", "Avg additional listings yr 2"),
        stat_column("$120", "K", "Avg revenue lift, year two"),
        stat_column("1.7", "×", "Typical ROI multiple"),
        stat_column("200", "+", "Active markets"),
    ]
    return section(
        cols,
        layout="boxed",
        padding=(40, 0, 40, 0),
        css_classes="section e-stats-wrap",
    )


# ────────────────────────── 4. HOW IT WORKS ──────────────────────────


def numbered_card(num: str, title: str, body: str) -> dict[str, Any]:
    return column(
        [
            html_widget(f'<span class="e-floating-card__num" aria-hidden="true">{num}</span>'),
            heading(title, header_size="h3", css_classes="e-floating-card__title"),
            text_editor(f'<p class="e-floating-card__body">{body}</p>',
                        css_classes="e-floating-card__body-wrap"),
        ],
        size=33,
        css_classes="e-floating-card e-floating-card--numbered",
    )


def how_it_works_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "How it works",
            "Three conversations.<br>One trajectory.",
            "No application. No casting call. The network grows by conversation, "
            "by fit, by readiness &mdash; on both sides.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    cards = [
        ("01", "The Discovery Call",
         "A 30-minute conversation. We walk through the network, the markets "
         "we&rsquo;re currently expanding into, and what we&rsquo;d need to see "
         "in your market for a show to make sense. You ask everything. No pitch."),
        ("02", "Brand Fit Conversation",
         "A deeper second call where we go through the brand work, the market, "
         "the team you&rsquo;d want to bring, and how a show in your market would "
         "actually work logistically. By this point, both sides know if it&rsquo;s a fit."),
        ("03", "On Set",
         "We bring the production crew to your market for the first shoot. "
         "From there you&rsquo;re part of the network &mdash; with the same playbook, "
         "weekly support, and national distribution every other host runs on."),
    ]
    grid = section([numbered_card(*c) for c in cards],
                   is_inner=True, css_classes="grid grid--3")

    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--how",
    )


# ────────────────────────── 5. WHAT YOU GET ──────────────────────────


def what_you_get_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "What the network includes",
            "Production-house craft.<br>National distribution. National network.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    cards = [
        ("01", "National Air Time",
         "Distribution across YouTube, Roku, Fire TV, Samsung TV, plus broadcast "
         "affiliates depending on your market. Episodes live across the streaming "
         "platforms that matter."),
        ("02", "On-Site Production Crew",
         "A full crew arrives in your market, on the schedule we agree to. "
         "Cinematic camera package, sound, lighting, and a director. Network "
         "premiere standard, every shoot day."),
        ("03", "Editorial Positioning",
         "We treat hosts as editorial figures, not advertisers. Each episode is "
         "built around the story of the market &mdash; the neighborhoods, the "
         "people, the trajectory. The brand work follows from that."),
        ("04", "The Same Playbook",
         "The marketing playbook, content templates, weekly coaching, and "
         "community access from Media AI. Hosts run the network on the same "
         "toolkit available to members."),
        ("05", "National Network",
         "1,200+ peers actively running shows in their markets. The under-the-radar "
         "asset of the network is how generously hosts share what&rsquo;s actually "
         "working in their market with everyone else&rsquo;s."),
        ("06", "Long-Range Asset",
         "Episodes are evergreen. The footage from a single shoot day works for "
         "years, across social, listing presentations, and the dashboard. The "
         "brand work compounds."),
    ]
    row1 = section([numbered_card(*c) for c in cards[:3]],
                   is_inner=True, css_classes="grid grid--3")
    row2 = section([numbered_card(*c) for c in cards[3:]],
                   is_inner=True, css_classes="grid grid--3")

    return section(
        [column([head_inner, row1, row2], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F8FAFB",
        css_classes="section section--elevated section--features",
    )


# ────────────────────────── 6. TRANSFORMATION (compare) ──────────────────────────


def compare_card(eyebrow: str, eyebrow_class: str, title: str, price_html: str,
                 features: list[tuple[bool, str]],
                 card_class: str) -> dict[str, Any]:
    list_html = "<ul class='e-compare__list'>"
    for is_check, txt in features:
        symbol = '<span class="e-compare__check">✓</span>' if is_check \
            else '<span class="e-compare__neutral">—</span>'
        list_html += f"<li>{symbol} {txt}</li>"
    list_html += "</ul>"

    return column(
        [
            text_editor(f'<span class="t-eyebrow {eyebrow_class}">{eyebrow}</span>',
                        css_classes="e-compare__eyebrow-wrap"),
            heading(title, header_size="h3",
                    css_classes="e-compare__title"),
            text_editor(f'<p class="e-compare__price">{price_html}</p>',
                        css_classes="e-compare__price-wrap"),
            html_widget(list_html),
        ],
        size=50,
        css_classes=card_class,
    )


def transformation_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "The difference",
            "Same agent.<br>Different brand altitude.",
            "What changes when local agents start operating with national-grade "
            "production behind them.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    before = compare_card(
        "Without the network", "",
        "The Local Operator",
        "Excellent at the work · Invisible in the market",
        [
            (False, "Listing photos and a static About page"),
            (False, "Sporadic social posts that don&rsquo;t compound"),
            (False, "Brand built on referrals only"),
            (False, "Production budgets reserved for top brokerages"),
            (False, "Story of the market told by someone else"),
        ],
        card_class="e-compare__card",
    )
    after = compare_card(
        "On the network", "t-brand",
        "The Market Authority",
        "<strong>Editorial</strong>&nbsp;authority across distribution that matters",
        [
            (True, "Network-grade segments across streaming and broadcast"),
            (True, "Compounding library of content from every shoot"),
            (True, "Brand recognition in the market, not just inside the database"),
            (True, "Production crew on the ground at network premiere standard"),
            (True, "Story of the market told in your voice"),
        ],
        card_class="e-compare__card e-compare__card--primary",
    )
    grid = section([before, after], is_inner=True, css_classes="e-compare")

    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--transformation",
    )


# ────────────────────────── 7. TESTIMONIALS ──────────────────────────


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
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    testimonials = [
        ("The discovery call was nothing like I expected. No pitch. They asked "
         "harder questions about my market than I&rsquo;d asked myself in five years.",
         "Clint Jordan", "Naples, FL", img("host-clint.jpg")),
        ("The crew arrived like they were producing a network premiere. Six "
         "months later I&rsquo;m still using footage from that first shoot day.",
         "Diante Lawrence", "Atlanta, GA", img("host-diante.jpeg")),
        ("What sold me was talking to other hosts. Twelve hundred agents "
         "who&rsquo;d already been through it &mdash; that&rsquo;s the most honest "
         "reference check you can run.",
         "Lloyd Fox", "Charleston, SC", img("host-lloyd.jpg")),
        ("People in my market introduce me by my segment now. The brand walks "
         "into the room before I do.",
         "Tara Polley", "Phoenix, AZ", img("host-tara.jpg")),
        ("The pace is humane. Production days are intense; the rest of the "
         "calendar is yours. They built the network to be sustainable, not extractive.",
         "Rhonda Gailey", "Nashville, TN", img("host-rhonda.png")),
        ("The footage from a single shoot day worked for two full years across "
         "listings, social, and presentations. Nothing else in my marketing "
         "budget had that life.",
         "John Brink", "Grand Rapids, MI", img("host-john.jpg")),
    ]
    row1 = section([testimonial_card(*t) for t in testimonials[:3]],
                   is_inner=True, css_classes="e-testimonials")
    row2 = section([testimonial_card(*t) for t in testimonials[3:]],
                   is_inner=True, css_classes="e-testimonials")

    return section(
        [column([head_inner, row1, row2], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--band",
    )


# ────────────────────────── 8. MARKETS ON AIR ──────────────────────────


def markets_column(region: str, cities: list[str]) -> dict[str, Any]:
    cities_html = "".join(f"<li>{c}</li>" for c in cities)
    return column(
        [
            heading(region, header_size="h4",
                    css_classes="e-markets__region"),
            text_editor(f'<ul class="e-markets__list">{cities_html}</ul>',
                        css_classes="e-markets__list-wrap"),
        ],
        size=25,
        size_tablet=50,
        size_mobile=100,
        css_classes="e-markets__item",
    )


def markets_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "The Network",
            "Where the shows run.",
            "Active shows across 200+ markets. These are a few of the regions "
            "running right now &mdash; real agents, real markets, real television.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    regions = [
        ("Southwest",
         ["Phoenix &middot; Arizona", "Scottsdale &middot; Arizona",
          "Las Vegas &middot; Nevada", "Albuquerque &middot; New Mexico"]),
        ("Southeast",
         ["Atlanta &middot; Georgia", "Nashville &middot; Tennessee",
          "Austin &middot; Texas", "Naples &middot; Florida"]),
        ("Midwest",
         ["Grand Rapids &middot; Michigan", "Indianapolis &middot; Indiana",
          "Columbus &middot; Ohio", "Kansas City &middot; Missouri"]),
        ("Pacific &amp; Mountain",
         ["San Diego &middot; California", "Portland &middot; Oregon",
          "Denver &middot; Colorado", "Boise &middot; Idaho"]),
    ]
    grid = section([markets_column(r, cs) for r, cs in regions],
                   is_inner=True, css_classes="e-markets__row")

    note = text_editor(
        '<p class="e-markets__note">Market availability is confirmed on the '
        "discovery call. Not every market has an open slot &mdash; we discuss "
        "yours specifically.</p>",
        css_classes="e-markets__note-wrap",
    )

    return section(
        [column([head_inner, grid, note], size=100, css_classes="e-markets")],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--soft section--markets",
    )


# ────────────────────────── 9. ROI CALCULATOR (static snapshot) ──────────────────────────


def roi_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "A back-of-envelope",
            "The math, simplified.",
            "Every market is different. Here&rsquo;s the model the network has "
            "watched run in roughly two hundred of them.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    # The ROI calculator's input/result blocks are bespoke — keep as html.
    roi_html = (
        '<div class="e-roi">'
        '<div class="e-roi__inputs">'
        '<div class="e-roi__field">'
        '<label for="roi-commission">Average commission per close</label>'
        '<input id="roi-commission" type="text" value="$15,000" readonly>'
        "</div>"
        '<div class="e-roi__field">'
        '<label for="roi-listings">Additional listings per year (typical host)</label>'
        '<input id="roi-listings" type="text" value="8" readonly>'
        "</div>"
        '<p style="font-size:var(--text-sm);color:var(--color-text-muted);">'
        "Inputs reflect the median host&rsquo;s second-year delta from the network. "
        "Real numbers vary by market and by year."
        "</p>"
        "</div>"
        '<div class="e-roi__results">'
        '<div class="e-roi__result">'
        '<span class="e-roi__result-label">Additional Annual Revenue</span>'
        '<span class="e-roi__result-value">$120,000</span>'
        "</div>"
        '<div class="e-roi__result e-roi__result--primary">'
        '<span class="e-roi__result-label">Typical Multiple on Investment</span>'
        '<span class="e-roi__result-value">~1.7×</span>'
        "</div>"
        '<p class="e-roi__note">'
        "Median outcome from year-two host data. Not a forecast. Discovery call "
        "covers the actual model."
        "</p>"
        "</div>"
        "</div>"
    )
    roi_col = column([html_widget(roi_html)], size=100)

    return section(
        [column([head_inner, roi_col], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--roi",
    )


# ────────────────────────── 10. TIMELINE (dark) ──────────────────────────


def timeline_step(num: str, title: str, body: str) -> dict[str, Any]:
    return column(
        [
            html_widget(f'<span class="e-timeline__num">{num}</span>'),
            heading(title, header_size="h3", color=WHITE,
                    css_classes="e-timeline__title"),
            text_editor(f'<p>{body}</p>', color="rgba(255,255,255,0.78)",
                        css_classes="e-timeline__body"),
        ],
        size=33,
        css_classes="e-timeline__step",
    )


def timeline_section() -> dict[str, Any]:
    head_col = column(
        [
            text_editor(
                '<span class="t-eyebrow">What happens after you book</span>',
                color="rgba(255,255,255,0.78)",
                css_classes="e-timeline__eyebrow",
            ),
            heading("Three steps. No pitch.", header_size="h2", color=WHITE,
                    css_classes="e-timeline__h"),
            text_editor(
                "<p>The discovery call is genuinely a discovery call &mdash; "
                "not a sales call with a softer label. Here&rsquo;s exactly how "
                "the conversation runs.</p>",
                color="rgba(255,255,255,0.78)",
                css_classes="e-timeline__lead",
            ),
        ],
        size=100,
        css_classes="e-timeline__head",
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    steps = [
        ("01", "Book the call",
         "You pick a slot on the calendar. We send a short prep doc &mdash; "
         "market, current marketing, what you&rsquo;d want a show to do for you. "
         "Five minutes to fill out."),
        ("02", "Internal review (48h)",
         "The team reads the prep doc, looks at the market, and decides whether "
         "a show makes sense for the network in your area right now. We&rsquo;re "
         "honest if it doesn&rsquo;t."),
        ("03", "The discovery call",
         "Thirty minutes. We answer everything. You ask everything. By the end "
         "you know whether you want a second conversation. So do we."),
    ]
    grid = section([timeline_step(*s) for s in steps],
                   is_inner=True, css_classes="e-timeline__steps")

    note = text_editor(
        '<p class="e-timeline__note">Confidential. Conversation only &mdash; '
        "no commitment, no contract, no application.</p>",
        color="rgba(255,255,255,0.6)",
        css_classes="e-timeline__note-wrap",
    )

    return section(
        [column([head_inner, grid, note], size=100, css_classes="e-timeline")],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color=INK_BG,
        css_classes="section section--timeline",
    )


# ────────────────────────── 11. BOOKING ──────────────────────────


def booking_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "Step 01",
            "Book a discovery call.",
            "No application form. No casting. A 30-minute conversation with "
            "someone on the network team.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    placeholder_html = (
        '<div class="e-booking__placeholder">'
        "GHL Native Calendar embed &mdash; placeholder.<br>"
        '<span style="font-size:0.85rem;">Per change-plan §5: GHL booking widget '
        "loads here in production.</span>"
        "</div>"
    )

    booking_col = column(
        [
            html_widget(placeholder_html),
            button("Book a Discovery Call", "#", size="lg",
                   css_classes="btn btn--primary btn--lg"),
            text_editor(
                '<p class="t-eyebrow" style="margin-top:var(--space-md);'
                'color:var(--color-text-faint);">Confidential · 30 minutes · No commitment</p>',
                css_classes="e-booking__fineprint",
            ),
        ],
        size=100,
        css_classes="e-booking",
    )

    return section(
        [column([head_inner, booking_col], size=100)],
        layout="boxed",
        content_width_px=720,
        padding=(80, 0, 80, 0),
        bg_color="#F8FAFB",
        css_classes="section section--elevated section--booking",
        custom_css="selector { scroll-margin-top: 80px; }",
    )


# ────────────────────────── 12. FAQ ──────────────────────────


def faq_section() -> dict[str, Any]:
    head_col = column(
        section_head("Common Questions", "About the network."),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    items = [
        ("How is this different from a marketing agency?",
         "<p>An agency makes ads about you. The network produces real television "
         "featuring you. The work is editorial &mdash; treated like a network premiere, "
         "not a sponsored spot &mdash; and it lives across distribution agencies "
         "don&rsquo;t have access to.</p>"),
        ("Is there an application process?",
         "<p>No. The network grows by conversation. The discovery call is the way "
         "in &mdash; and it&rsquo;s a real conversation, not a screening call with "
         "a softer label.</p>"),
        ("What kind of agent does the network look for?",
         "<p>Top-performing local agents who already do excellent work and want a "
         "brand that matches that work. Reputation in the market matters more than "
         "sales volume. We&rsquo;re looking for editorial figures, not high-volume "
         "machines.</p>"),
        ("How much time does being on the network take?",
         "<p>Production days are intense &mdash; usually a full day or two per shoot, "
         "scheduled in advance. The rest of the calendar is yours. Hosts run their "
         "real-estate practice as their day job. The network is built to be "
         "sustainable, not extractive.</p>"),
        ("What does it cost?",
         "<p>Investment is structured per market and discussed on the discovery call, "
         "not posted publicly. The math is real and we walk through it. The network "
         "isn&rsquo;t a fit for everyone &mdash; we&rsquo;d rather both sides know "
         "that early.</p>"),
        ("What if I&rsquo;m not ready for a show yet but want the marketing playbook?",
         '<p>Start with Media AI. Same playbook. $99 a month. Build the brand work '
         "first &mdash; if a show in your market makes sense down the road, the "
         "discovery call will be a much shorter conversation when you get there.</p>"),
        ("Can I talk to current hosts?",
         "<p>Yes &mdash; that&rsquo;s usually the second conversation. We&rsquo;ll "
         "connect you with two or three hosts in adjacent markets after the discovery "
         "call. They&rsquo;ll tell you the unfiltered version. We encourage it.</p>"),
        ("How long has the network been running?",
         "<p>Fourteen years on air. Multiple shows across broadcast and streaming. "
         "Currently 1,200+ hosts across 200+ markets. The network is at the point "
         "where joining it is a known quantity, not an experiment.</p>"),
    ]
    accordion = accordion_widget(items, css_classes="e-faq")

    return section(
        [column([head_inner, accordion], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--band",
    )


# ────────────────────────── 13. BOTTOM CTA ──────────────────────────


def bottom_cta_section() -> dict[str, Any]:
    inner = column(
        [
            text_editor(
                '<span class="t-eyebrow e-promo__eyebrow">By invitation · By conversation</span>',
                css_classes="e-promo__eyebrow-wrap",
            ),
            heading("Start the conversation.", header_size="h2", color=WHITE,
                    css_classes="e-promo__headline"),
            text_editor(
                '<p class="e-promo__lead" style="color:rgba(255,255,255,0.78);">'
                "Thirty minutes. No pitch. We answer the questions you&rsquo;d ask "
                "anyone before letting them produce a show in your market.</p>",
                css_classes="e-promo__lead-wrap",
            ),
            button("Book a Discovery Call", "#book", size="lg",
                   css_classes="btn btn--primary btn--lg"),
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
        stats_section(),
        how_it_works_section(),
        what_you_get_section(),
        transformation_section(),
        testimonials_section(),
        markets_section(),
        roi_section(),
        timeline_section(),
        booking_section(),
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

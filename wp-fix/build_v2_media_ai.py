"""Phase 2 — Native-Elementor builder for the new Media AI page.

Mirrors `wp-adtv-new/media-ai.html` with native widgets so each headline, body
paragraph, button, image, and FAQ Q/A can be edited in the Elementor UI.
Bespoke layouts (the floating Member card with check-list, the tagline strip,
numbered feature cards) keep their visual chrome via small html widgets, but
the editable copy around them is always native.

Output:
  wp-fix/v2_pages/v2_media_ai.elementor.json
  wp-fix/v2_pages/v2_media_ai.custom_css.css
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
OUT_JSON = os.path.join(OUT_DIR, "v2_media_ai.elementor.json")
OUT_CSS = os.path.join(OUT_DIR, "v2_media_ai.custom_css.css")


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
      <a href="/adtv/media-ai/" class="is-active">Media AI</a>
      <a href="/adtv/learn-more/">Learn More</a>
    </nav>
    <a href="#join" class="btn btn--primary btn--sm e-header__cta">Join MediaAI</a>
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
    <a href="#join" class="btn btn--primary e-drawer__cta">Join MediaAI</a>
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


# ────────────────────────── 1. HERO (Media AI variant) ──────────────────────────


CHECK_SVG = (
    '<svg viewBox="0 0 12 12" fill="none">'
    '<path d="M2 6.5L4.8 9 10 3.5" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    "</svg>"
)


def hero_section() -> dict[str, Any]:
    """Split hero: copy + lead + 2 CTAs on the left, Member card on the right.
    The Member card is bespoke (pills, gradient header, check-list with SVGs)
    so it's a single html widget — but the headline, lead, eyebrow, and CTAs
    around it are all native and editable."""
    eyebrow = text_editor(
        '<span class="t-eyebrow e-hero__eyebrow">Membership · Path A</span>',
        css_classes="e-hero__eyebrow-wrap",
    )
    headline = heading(
        'Not ready for the full network? <span class="t-display--accent">Start here.</span>',
        header_size="h1",
        css_classes="e-hero__headline",
    )
    lead = text_editor(
        "<p>Get the same marketing training, coaching, and community that "
        "1,200+ American Dream hosts use &mdash; at a fraction of the cost. "
        "Build your brand now. Step on camera when you&rsquo;re ready.</p>",
        css_classes="e-hero__lead",
    )
    primary_cta = button(
        "Join MediaAI — $99/month", "#join", size="lg",
        css_classes="btn btn--primary btn--lg",
    )
    ghost_cta = button(
        "Book a Free Call", "#", size="lg",
        primary=False, bg="transparent", color=PRIMARY,
        border_color=PRIMARY, border_width_px=2,
        css_classes="btn btn--ghost btn--lg",
    )
    copy_col = column(
        [eyebrow, headline, lead, primary_cta, ghost_cta],
        size=58, css_classes="e-hero__copy",
    )

    member_card_html = (
        '<article class="e-floating-card e-floating-card--member">'
        '<span class="pill pill--brand e-floating-card__pill-tl">Member</span>'
        '<div class="e-floating-card__head">'
        '<h2 class="e-floating-card__title">Media&nbsp;AI</h2>'
        '<span class="e-floating-card__subtitle">Media + Marketing + AI + Real Estate</span>'
        "</div>"
        '<ul class="e-floating-card__check-list">'
        f'<li><span class="e-floating-card__check" aria-hidden="true">{CHECK_SVG}</span>Marketing Training</li>'
        f'<li><span class="e-floating-card__check" aria-hidden="true">{CHECK_SVG}</span>Community Access</li>'
        f'<li><span class="e-floating-card__check" aria-hidden="true">{CHECK_SVG}</span>Weekly Coaching</li>'
        f'<li><span class="e-floating-card__check" aria-hidden="true">{CHECK_SVG}</span>Content Templates</li>'
        "</ul>"
        '<span class="pill pill--success e-floating-card__pill-br">'
        '<span style="width:6px;height:6px;border-radius:50%;background:var(--color-success);display:inline-block;"></span>'
        " Active"
        "</span>"
        "</article>"
    )
    visual_col = column(
        [html_widget(member_card_html)],
        size=42, css_classes="e-hero__visual",
    )

    return section(
        [copy_col, visual_col],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="e-hero e-hero--media-ai",
    )


# ────────────────────────── 2. TAGLINE STRIP ──────────────────────────


def tagline_section() -> dict[str, Any]:
    html = (
        '<div class="tagline-strip">'
        "<span>Media</span>"
        '<span class="tagline-strip__dot" aria-hidden="true"></span>'
        "<span>Marketing</span>"
        '<span class="tagline-strip__dot" aria-hidden="true"></span>'
        '<span style="color:var(--color-brand);">AI</span>'
        '<span class="tagline-strip__dot" aria-hidden="true"></span>'
        "<span>Real Estate</span>"
        "</div>"
        '<hr class="divider">'
    )
    return section(
        [column([html_widget(html)], size=100)],
        layout="boxed",
        css_classes="section section--tagline",
    )


# ────────────────────────── shared section header helper ──────────────────────────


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


# ────────────────────────── 3. FEATURES — 6 numbered cards ──────────────────────────


def numbered_card(num: str, title: str, body: str) -> dict[str, Any]:
    return column(
        [
            html_widget(f'<span class="e-floating-card__num" aria-hidden="true">{num}</span>'),
            heading(title, header_size="h3",
                    css_classes="e-floating-card__title"),
            text_editor(f'<p class="e-floating-card__body">{body}</p>',
                        css_classes="e-floating-card__body-wrap"),
        ],
        size=33,
        css_classes="e-floating-card e-floating-card--numbered",
    )


def features_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "What&rsquo;s inside",
            "Six pillars.<br>One membership.",
            "The same playbook the network runs on, packaged for solo agents who "
            "want the brand without the camera &mdash; yet.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    cards = [
        ("01", "Marketing Playbook",
         "The brand-building craft that turns a local agent into a recognizable "
         "market authority. Structured modules, monthly themes, weekly drops "
         "&mdash; all production-house-grade."),
        ("02", "Content Library",
         "On-brand templates for scripts, captions, thumbnails, and ad creative. "
         "Same assets the network uses. Drop in your photos, ship in minutes "
         "&mdash; not days."),
        ("03", "Community Access",
         "A private network of 1,200+ hosts and members. Threads for every "
         "market, weekly live events, and small mastermind cells where peers "
         "actually critique each other&rsquo;s work."),
        ("04", "Weekly Coaching",
         "Live group coaching with the team that produces the shows. Bring real "
         "work, get specific feedback, leave with the next step. Replays "
         "available for every session."),
        ("05", "Brand Dashboard",
         "One home for your brand assets, scheduled posts, and progress against "
         "the monthly plan. Built around the brand, not the busywork."),
        ("06", "Fast-Track Path",
         "For the small fraction of members who want the camera too: a clear, "
         "consultative path from member to discovery call about the on-air "
         "network. By invitation, when the brand work is ready."),
    ]
    row1 = section([numbered_card(*c) for c in cards[:3]],
                   is_inner=True, css_classes="grid grid--3")
    row2 = section([numbered_card(*c) for c in cards[3:]],
                   is_inner=True, css_classes="grid grid--3")

    return section(
        [column([head_inner, row1, row2], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--features",
    )


# ────────────────────────── 4. COMPARE ──────────────────────────


def compare_card(eyebrow: str, eyebrow_class: str, title: str, price_html: str,
                 features: list[tuple[bool, str]],
                 cta_text: str, cta_url: str, primary_cta: bool,
                 card_class: str) -> dict[str, Any]:
    list_html = "<ul class='e-compare__list'>"
    for is_check, txt in features:
        symbol = '<span class="e-compare__check">✓</span>' if is_check \
            else '<span class="e-compare__neutral">—</span>'
        list_html += f"<li>{symbol} {txt}</li>"
    list_html += "</ul>"

    if primary_cta:
        cta_widget = button(cta_text, cta_url,
                            css_classes="btn btn--primary")
    else:
        cta_widget = button(cta_text, cta_url, primary=False,
                            bg="transparent", color=PRIMARY,
                            border_color=PRIMARY, border_width_px=2,
                            css_classes="btn btn--ghost")
    return column(
        [
            text_editor(f'<span class="t-eyebrow {eyebrow_class}">{eyebrow}</span>',
                        css_classes="e-compare__eyebrow-wrap"),
            heading(title, header_size="h3",
                    css_classes="e-compare__title"),
            text_editor(f'<p class="e-compare__price">{price_html}</p>',
                        css_classes="e-compare__price-wrap"),
            html_widget(list_html),
            cta_widget,
        ],
        size=50,
        css_classes=card_class,
    )


def compare_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "Two Paths",
            "Pick the one<br>that fits today.",
            "Both paths share the same playbook. One is open to anyone, the "
            "other is selective.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    card_a = compare_card(
        "Path A · Open", "t-brand",
        "Media AI Membership",
        "<strong>$99</strong>&nbsp;/ month · Cancel any time",
        [
            (True,  "Marketing playbook &amp; weekly drops"),
            (True,  "Content templates &amp; brand asset library"),
            (True,  "Private community of 1,200+ hosts &amp; members"),
            (True,  "Live weekly coaching with the production team"),
            (True,  "Brand dashboard"),
            (False, "National TV airtime"),
            (False, "Production crew on the ground"),
        ],
        "Join MediaAI", "#join", primary_cta=True,
        card_class="e-compare__card e-compare__card--primary",
    )
    card_b = compare_card(
        "Path B · Selective", "",
        "American Dream Network",
        "By conversation · Discovery call",
        [
            (True,  "Everything in Media AI"),
            (True,  "National TV airtime on shows"),
            (True,  "Production crew on the ground in your market"),
            (True,  "Editorial featured-host positioning"),
            (True,  "Network of top-performing peers"),
            (False, "Open enrollment"),
            (False, "Self-serve checkout"),
        ],
        "Learn More About ADM", "/adtv/learn-more/", primary_cta=False,
        card_class="e-compare__card",
    )
    grid = section([card_a, card_b], is_inner=True,
                   css_classes="e-compare")

    return section(
        [column([head_inner, grid], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F8FAFB",
        css_classes="section section--elevated",
    )


# ────────────────────────── 5. PRICING ──────────────────────────


def pricing_section() -> dict[str, Any]:
    head_col = column(
        section_head(
            "Pricing",
            "One tier.<br>No upsells.",
            "Cancel any time. Step on camera when you&rsquo;re ready &mdash; "
            "the host route is by conversation, not application.",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    pricing_card_html = (
        '<div class="e-pricing">'
        '<span class="pill pill--brand e-pricing__eyebrow">Media&nbsp;AI Membership</span>'
        '<div class="e-pricing__price">'
        '<span class="e-pricing__price-amount">$99</span>'
        '<span class="e-pricing__price-cycle">per month</span>'
        "</div>"
        '<div class="e-pricing__includes">'
        "<ul>"
        '<li><span class="e-pricing__check">✓</span> Marketing playbook &amp; weekly training drops</li>'
        '<li><span class="e-pricing__check">✓</span> Content templates &amp; brand asset library</li>'
        '<li><span class="e-pricing__check">✓</span> Private community of 1,200+ hosts &amp; members</li>'
        '<li><span class="e-pricing__check">✓</span> Live weekly coaching with the production team</li>'
        '<li><span class="e-pricing__check">✓</span> Brand dashboard</li>'
        '<li><span class="e-pricing__check">✓</span> Cancel any time</li>'
        "</ul>"
        "</div>"
        '<div class="cluster" style="justify-content:center;">'
        '<a href="#" class="btn btn--primary btn--lg">Join MediaAI &mdash; $99/month</a>'
        "</div>"
        '<p class="t-eyebrow" style="margin-top:var(--space-md);color:var(--color-text-faint);">'
        "Secure checkout · PayTrace</p>"
        "</div>"
    )
    pricing_col = column([html_widget(pricing_card_html)], size=100)

    return section(
        [column([head_inner, pricing_col], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        css_classes="section section--pricing",
    )


# ────────────────────────── 6. TESTIMONIALS (6) ──────────────────────────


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
        section_head(
            "Voices from the Network",
            "What members say.",
            "Some you&rsquo;ll recognize. Most are local agents who built "
            "recognizable brands.",
            align="left",
        ),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    testimonials = [
        ("You can&rsquo;t out-work bad marketing. The agents who win the next "
         "decade will be the ones who treat their brand like an asset. American "
         "Dream Media gets that &mdash; and they&rsquo;ve built the playbook for it.",
         "Grant Cardone", "Cardone Capital", img("featured-grant.png")),
        ("The production quality American Dream brings to local real estate is "
         "the highest standard I&rsquo;ve seen in the space. They make local "
         "agents look like national figures &mdash; because they treat them that way.",
         "Tom Ferry", "Ferry International", img("featured-tom.jpg")),
        ("A great brand is leverage. The Media AI playbook is the same one I&rsquo;d "
         "build today if I were starting over &mdash; and they&rsquo;ve compressed "
         "years of production-house knowledge into something an agent can actually "
         "use this week.",
         "Ryan Serhant", "SERHANT.", img("featured-ryan.webp")),
        ("I joined Media AI before there was any conversation about the show. "
         "By month four, the brand work was strong enough that the discovery "
         "call felt like a continuation of work I was already doing. That order matters.",
         "Tara Polley", "Phoenix, AZ", img("host-tara.jpg")),
        ("The weekly coaching is what unlocked it for me. Bringing real work "
         "to a room that&rsquo;s seen a thousand versions of it &mdash; that&rsquo;s "
         "where the months of progress that should take years actually happen.",
         "John Brink", "Grand Rapids, MI", img("host-john.jpg")),
        ("The community alone is worth the price. Twelve hundred members who&rsquo;ve "
         "already solved the brand problems I&rsquo;m working on this quarter "
         "&mdash; and they&rsquo;re generous about it. That doesn&rsquo;t exist anywhere else.",
         "Karen Stone", "Austin, TX", img("host-karen.jpeg")),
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


# ────────────────────────── 7. FOUNDER QUOTE CARD ──────────────────────────


def founder_section() -> dict[str, Any]:
    eyebrow = text_editor(
        '<span class="t-eyebrow" style="display:inline-block;margin-bottom:var(--space-lg);">Founder</span>',
        css_classes="e-founder__eyebrow-wrap",
    )
    quote = text_editor(
        '<blockquote>You can&rsquo;t gain market share without being a great '
        "marketer.</blockquote>",
        css_classes="e-floating-card__quote",
    )
    cite_html = (
        '<div class="cluster" style="gap:var(--space-md);">'
        '<div style="width:56px;height:56px;border-radius:50%;overflow:hidden;background:var(--color-brand-soft);">'
        f'<img src="{img("craig-sewing.png")}" alt="Craig Sewing" '
        'style="width:100%;height:100%;object-fit:cover;">'
        "</div>"
        "<cite>Craig Sewing &mdash; Founder, American Dream Media</cite>"
        "</div>"
    )
    card_col = column(
        [eyebrow, quote, html_widget(cite_html)],
        size=100,
        css_classes="e-floating-card e-floating-card--quote",
    )
    return section(
        [card_col],
        layout="boxed",
        content_width_px=720,
        padding=(80, 0, 80, 0),
        css_classes="section section--founder",
    )


# ────────────────────────── 8. FAQ ──────────────────────────


def faq_section() -> dict[str, Any]:
    head_col = column(
        section_head("Common Questions", "About the membership."),
        size=100,
    )
    head_inner = section([head_col], is_inner=True,
                         css_classes="section__head-row")

    items = [
        ("What&rsquo;s included in Media AI?",
         "<p>Six pillars: the marketing playbook, the content template library, "
         "community access, weekly live coaching, the brand dashboard, and a "
         "fast-track path for the small fraction of members who later want a "
         "discovery call about the on-air network. It&rsquo;s the same playbook "
         "the network runs on.</p>"),
        ("Can I cancel?",
         "<p>Yes &mdash; any time, month-to-month. Membership is built to be "
         "useful from month one, not as a long-term contract you have to argue "
         "your way out of.</p>"),
        ("How is this different from being a host on the shows?",
         "<p>Media AI is the accessible entry tier &mdash; open to anyone serious "
         "about building a brand, $99 a month, no conversation required. The "
         "on-air host network is selective and structured by invitation. Both "
         "run on the same playbook; the difference is whether there&rsquo;s a "
         "camera, a crew, and a market-level show built around you.</p>"),
        ("Will I end up on TV?",
         "<p>Build the brand first. Camera is downstream and not promised by "
         "membership. What we can promise is that if a host conversation makes "
         "sense for your market in the future, you&rsquo;ll already be doing the "
         "work that makes that conversation productive.</p>"),
        ("Who is this membership for?",
         "<p>Three types of agents tend to get the most out of it: established "
         "solo agents who feel under-marketed for the deals they&rsquo;re actually "
         "doing; newer agents who want a brand foundation that compounds; and "
         "team leaders who want their bench on the same playbook.</p>"),
        ("Do I need to be on a team or brokerage?",
         "<p>No. Media AI works for solo agents, two-person teams, full teams, "
         "and entire brokerage operations. The content scales with you. We have "
         "all four shapes represented in the membership today.</p>"),
    ]
    accordion = accordion_widget(items, css_classes="e-faq")

    return section(
        [column([head_inner, accordion], size=100)],
        layout="boxed",
        padding=(80, 0, 80, 0),
        bg_color="#F1F6F8",
        css_classes="section section--band",
    )


# ────────────────────────── 9. BOTTOM CTA ──────────────────────────


def bottom_cta_section() -> dict[str, Any]:
    inner = column(
        [
            text_editor(
                '<span class="t-eyebrow e-promo__eyebrow">Membership · $99/month</span>',
                css_classes="e-promo__eyebrow-wrap",
            ),
            heading("Build your brand now.<br>Step on camera when you&rsquo;re ready.",
                    header_size="h2", color=WHITE,
                    css_classes="e-promo__headline"),
            button("Join MediaAI", "#join", size="lg",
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


# ────────────────────────── page-local CSS ──────────────────────────
# media-ai.html embeds its pricing-block CSS inline. We extract the same rules
# here so they get appended to the concatenated component CSS at build time.

PAGE_LOCAL_CSS = """
/* === media-ai page-local: pricing block === */
.e-pricing {
  max-width: 32rem;
  margin-inline: auto;
  background: var(--color-bg);
  border: 1px solid var(--color-divider);
  border-radius: var(--radius-card);
  padding: var(--space-2xl);
  box-shadow: var(--shadow-card);
  text-align: center;
  position: relative;
}
.e-pricing__eyebrow { display: inline-block; margin-bottom: var(--space-md); }
.e-pricing__price {
  font-family: var(--font-display);
  color: var(--color-ink);
  line-height: 0.95;
  letter-spacing: -0.005em;
}
.e-pricing__price-amount { font-size: clamp(4rem, 3rem + 4vw, 6rem); }
.e-pricing__price-cycle {
  display: block;
  font-family: var(--font-body);
  font-size: 0.95rem;
  font-weight: 600;
  letter-spacing: var(--tracking-eyebrow);
  text-transform: uppercase;
  color: var(--color-text-muted);
  margin-top: var(--space-xs);
}
.e-pricing__includes {
  text-align: left;
  margin: var(--space-xl) 0;
  padding: var(--space-lg) 0;
  border-top: 1px solid var(--color-divider);
  border-bottom: 1px solid var(--color-divider);
}
.e-pricing__includes ul { display: grid; gap: var(--space-md); }
.e-pricing__includes li {
  display: flex; align-items: center; gap: var(--space-sm);
  font-size: 0.95rem;
}
.e-pricing__check {
  flex: 0 0 22px; width: 22px; height: 22px;
  border-radius: 50%;
  background: var(--color-success-soft);
  color: var(--color-success);
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 0.7rem; font-weight: 900;
}
"""


# ────────────────────────── compose ──────────────────────────


def build() -> tuple[list[dict[str, Any]], str]:
    elementor: list[dict[str, Any]] = [
        chrome_section(HEADER_HTML, "e-page-chrome e-page-chrome--top"),
        hero_section(),
        tagline_section(),
        features_section(),
        compare_section(),
        pricing_section(),
        testimonials_section(),
        founder_section(),
        faq_section(),
        bottom_cta_section(),
        chrome_section(FOOTER_HTML, "e-page-chrome e-page-chrome--bottom"),
    ]
    custom_css = css_inject.load_concat_css() + "\n\n" + PAGE_LOCAL_CSS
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

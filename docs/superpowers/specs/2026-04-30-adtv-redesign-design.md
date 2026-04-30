# ADTV Redesign — Phase 1 Design Spec

**Date:** 2026-04-30
**Author:** First Movers (with Varun)
**Status:** Approved for implementation
**Style direction:** Light Luxury / Modern Editorial
**Phase scope:** Header + Footer + Home + Media AI page

---

## 1. Context

The ADTV WordPress/Elementor site at `https://1.josh.wpfarmpowered.com/adtv` is being rebuilt per the change plan in `ADTV_Website_Change_Plan.md` (2026-04-29, derived from client meetings 2026-04-28). This spec covers the **visual redesign** axis — the change plan document covers content, copy, CTA hierarchy, and conversion paths; this spec defines how those decisions get expressed in a new design language.

The existing typography, color palette, schema, and functionality are preserved. What changes is the layout, section composition, and component patterns — every section from the current site is kept but restyled.

## 2. Goals & non-goals

**Goals:**
- Establish a reusable component system in static HTML/CSS/JS that maps cleanly into Elementor in Phase 2.
- Land the design language on Home + Media AI first (Path A — the conversion-priority pair).
- Honor the change plan brief: Hollywood / Emmy / Telly prestige, black-tie, exclusive, consultative, no cutesy framing.
- Keep all design tokens (color, type) identical to the current site so the WP theme can absorb the new layouts without re-skinning.

**Non-goals (Phase 1):**
- Learn More ADM, Events, Watch pages. Reuse Phase 1 components when those land.
- Elementor builder scripts. Separate effort once HTML is approved.
- Final copy. Lori-owned wording rendered as visible `[LORI — ...]` placeholders.
- PayTrace / GHL / Lightspeed integrations. Out of website scope per change plan §10.

## 3. Style direction

**Light Luxury / Modern Editorial** — Apple keynote × The Wing.

- Bright off-white surfaces, generous spacing, soft layered drop-shadows.
- Restrained color: mostly mono ink-on-white, brand blue used as accent, not as flood.
- Bebas Neue used as quiet display rather than shouting (clamp-scaled, never hard-coded enormous).
- Each section reads as a "card moment" floating on light bg — the floating product card from change-plan §4 becomes the recurring motif.
- Differentiates clearly from the current dark video-noise hero, which Dan flagged as too busy.

## 4. File structure

```
wp-adtv-new/
├── index.html                # Home
├── media-ai.html             # Media AI (was Academy)
├── README.md
├── lint.sh                   # Banned-word guard
└── assets/
    ├── css/
    │   ├── tokens.css        # Design tokens
    │   ├── base.css          # Reset, typography, prefers-reduced-motion
    │   ├── layout.css        # Container, grid, section spacing
    │   └── components/
    │       ├── header.css
    │       ├── footer.css
    │       ├── hero.css
    │       ├── floating-card.css
    │       ├── platform-grid.css
    │       ├── promo-block.css
    │       ├── testimonial.css
    │       ├── faq.css
    │       └── reveal.css
    ├── js/
    │   ├── nav.js
    │   ├── reveal.js
    │   └── faq.js
    └── img/                  # Sourced from wp-export/media/files/
```

## 5. Design tokens

```css
:root {
  /* Brand (preserved from current site) */
  --color-brand: #057EC0;
  --color-brand-light: #38B8EA;
  --color-brand-soft: #E4EDF5;

  /* Surfaces */
  --color-bg: #FFFFFF;
  --color-bg-elevated: #FAFBFC;
  --color-divider: rgba(15, 23, 42, 0.08);

  /* Ink */
  --color-ink: #0A1B2E;
  --color-text: #1E2A3A;
  --color-text-muted: #5A6B7E;

  /* Status */
  --color-success: #059669;

  /* Type */
  --font-display: 'Bebas Neue', system-ui, sans-serif;
  --font-body: 'Lato', system-ui, sans-serif;
  --font-serif: 'Roboto Slab', Georgia, serif;

  /* Type scale (fluid) */
  --text-eyebrow: 0.75rem;
  --text-base: 1rem;
  --text-lead: 1.125rem;
  --text-h3: 1.5rem;
  --text-h2: clamp(2rem, 1.5rem + 2vw, 3rem);
  --text-h1: clamp(2.75rem, 2rem + 4vw, 5rem);
  --text-display: clamp(3.5rem, 2.5rem + 6vw, 7rem);

  /* Spacing */
  --space-2xs: 0.25rem;
  --space-xs: 0.5rem;
  --space-sm: 0.75rem;
  --space-md: 1rem;
  --space-lg: 1.5rem;
  --space-xl: 2.5rem;
  --space-2xl: 4rem;
  --space-section: clamp(4rem, 3rem + 5vw, 8rem);

  /* Layout */
  --container-max: 1240px;
  --container-narrow: 920px;

  /* Radii */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 16px;
  --radius-card: 20px;

  /* Shadow (light luxury — soft layered) */
  --shadow-card: 0 1px 2px rgba(15,23,42,0.04), 0 12px 28px -8px rgba(15,23,42,0.08);
  --shadow-elevated: 0 1px 2px rgba(15,23,42,0.04), 0 24px 48px -12px rgba(15,23,42,0.12);

  /* Motion */
  --duration-fast: 180ms;
  --duration-normal: 320ms;
  --duration-slow: 600ms;
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
}
```

Tokens are the contract Phase 2 Elementor mirror must preserve verbatim.

## 6. Component catalog (9 patterns)

Each component is a self-contained CSS module in `assets/css/components/<name>.css` with a stable class hook used by both the HTML prototype and the Phase 2 Elementor builder.

### 6.1 EditorialHeader (`.e-header`)
Sticky white. Wordmark left in Bebas (`AMERICAN DREAM MEDIA`). Center nav: `Home` · `Media AI` · `Learn More`. Right CTA: solid blue `Join MediaAI`. Underline-on-hover for nav links, no harsh borders. Mobile: drawer triggered by `nav.js`.

### 6.2 EditorialHero (`.e-hero`)
Split layout, two variants:
- **Home variant (`.e-hero--home`):** Left = eyebrow + Bebas display headline + Lato lead + dual CTAs (`Join MediaAI` solid + `Learn More About American Dream Media` ghost). Right = single calm hero photo with thin frame. **No looping video** per change-plan §3.
- **Media AI variant (`.e-hero--media-ai`):** Left = Bebas headline + Lato subhead + dual CTAs (`Join MediaAI — $99/month` solid + `Book a Free Call` ghost). Right = floating Member card (see §6.3) with `MEMBER` pill top-left, 4 green-check items, `ACTIVE` blue pill bottom-right per change-plan §4.

### 6.3 FloatingCard (`.e-floating-card`)
The recurring motif. White surface, `--shadow-card`, `--radius-card`, optional `.pill--top-left` and `.pill--bottom-right` slots. Used for: Member card, value-prop tiles, founder/quote cards, show-clip tiles. Hover: 4-8px translateY + shadow upgrade to `--shadow-elevated`.

### 6.4 PlatformGrid (`.e-platform-grid`)
Bordered tile per platform logo. Linked. Hover: lift + brand-soft border tint. Responsive: 2×4 mobile → 1×8 desktop. Logo set verified against change-plan §3 (YouTube, Roku, Fire TV, Samsung TV confirmed; Tubi, Bloomberg pending client verification; Amazon Prime explicitly excluded).

### 6.5 EditorialPromoBlock (`.e-promo`)
Full-width section. Eyebrow + Bebas headline + Lato sub + dual CTA. Modifiable hierarchy (per change-plan §3 Authority block, the `Watch the Show` button is solid blue and `Explore the Host Program` is the ghost — opposite of the current site). Background: `--color-bg-elevated`.

### 6.6 TestimonialPulls (`.e-testimonial`)
Vertical serif pull-quotes (Roboto Slab), host name + market in caps eyebrow underneath. Replaces the curved animated marquee from current site — too animated for light-luxury.

### 6.7 FAQAccordion (`.e-faq`)
Light dividers. `+` indicator that rotates 45° to `×` on open. Smooth height transition via `grid-template-rows: 0fr → 1fr`. Group-titled with caps eyebrow. Behavior: `faq.js`.

### 6.8 EditorialFooter (`.e-footer`)
Large wordmark left, three-column nav middle, social/contact right. Single fine top rule. Below: small copyright + legal in `--color-text-muted`. Replaces "American Dream TV" branding strings with "American Dream Media" per change-plan §8.

### 6.9 RevealOnScroll (`.adtv-reveal`)
IntersectionObserver-based blur-fade-in. Initial: `opacity: 0; filter: blur(8px); transform: translateY(16px);` Active: `opacity: 1; filter: none; transform: none;` Duration 480ms, `--ease-out`, 60ms sibling stagger. Behavior: `reveal.js`. Honors `prefers-reduced-motion: reduce` (instant reveal, no blur).

## 7. Page compositions

### 7.1 Home (`index.html`)

| # | Section | Component | Notes |
|---|---------|-----------|-------|
| 1 | Header | `e-header` | Shared |
| 2 | Hero | `e-hero--home` | Calm photo right, no looping video |
| 3 | Craig pull-quote band | `e-testimonial` (single) | Serif, on `--brand-soft` |
| 4 | Platform grid | `e-platform-grid` | Verify Tubi/Bloomberg before launch |
| 5 | Authority promo | `e-promo` | Hierarchy: solid `Watch the Show`, ghost `Explore the Host Program` |
| 6 | Show clips 3-up | `e-floating-card` × 3 | Inside-the-network tiles |
| 7 | Testimonial pulls | `e-testimonial` | 3 pulls, static stack |
| 8 | FAQ | `e-faq` | `[LORI]` markers for placeholder copy |
| 9 | Bottom CTA band | `e-promo` (variant) | `Join MediaAI` solid + `Learn More` ghost |
| 10 | Footer | `e-footer` | Shared |

**Removed from current Home per change plan §3:** Empower / Entertain / Inspire strip (entirely), "New" badge from hero, looping video hero background.

### 7.2 Media AI (`media-ai.html`)

| # | Section | Component | Notes |
|---|---------|-----------|-------|
| 1 | Header | `e-header` | Shared |
| 2 | Hero | `e-hero--media-ai` | Member card right per §4 |
| 3 | Tagline strip | inline | `MEDIA + MARKETING + AI + REAL ESTATE` per §4 |
| 4 | Value-prop 3-up | `e-floating-card` × 3 | Marketing Training / Community / Coaching |
| 5 | Pricing | inline | Single `$99/month` tier — Starter/Growth/Pro removed per §4 |
| 6 | Founder card | `e-floating-card` | Craig quote: *"You can't gain market share without being a great marketer."* |
| 7 | FAQ | `e-faq` | `[LORI]` placeholders |
| 8 | Bottom CTA | `e-promo` (variant) | Single `Join MediaAI` |
| 9 | Footer | `e-footer` | Shared |

**Page identity changes per §4:** Title and slug renamed from "Academy" to "Media AI." Wordmark on this page = "Media AI" not "AD Academy."

## 8. Copy strategy

- Change-plan-specified wording used verbatim everywhere it's given (CTA labels, banned words, brand names).
- Lori-owned copy rendered as `<p data-copy="lori">[LORI — consultative headline pattern]</p>` so it's visible in client review and trivially `grep`-able when she sends rewrites.
- Plural "shows" not "the show" sitewide per §1.
- Brand string: "American Dream Media" (not "American Dream TV") in all new chrome (header wordmark, footer copyright). Existing references to ADTV in pulled content stay until Lori's rewrite lands.

## 9. Image strategy

Real assets only — no gray placeholders. Sourced from `wp-export/media/files/` (host portraits, platform logos, show stills already present). The `assets/img/` directory copies or symlinks the specific files used per page; no full-folder copy. Hero photos chosen for "calm, prestige" feel — not action shots.

If a needed asset genuinely doesn't exist yet (e.g., a fresh hero shot), section uses a labeled `[ASSET — describe what's needed]` block, not a gray rectangle.

## 10. Banned-word guard

`lint.sh` greps the prototype tree for forbidden phrases per change-plan §1:

```bash
#!/usr/bin/env bash
# Run from project root: ./wp-adtv-new/lint.sh
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
PATTERNS='(Apply Now|Become a Host|Casting|AD Academy)'
if grep -RInE "$PATTERNS" "$ROOT" --include='*.html' --include='*.md' --include='*.css'; then
  echo "BLOCKED: banned wording present"
  exit 1
fi
echo "OK: no banned wording"
```

The phrase "Academy" alone is not banned (American Dream Academy is a real internal training tool per §1). The banned form is `AD Academy` used as the `$99/month` program brand — that's now `Media AI`.

Run the lint manually after each save during Phase 1; in Phase 2, extend it to scan `wp-fix/draft_pages/*.json` after each builder run.

## 11. Motion principles

- Respect `prefers-reduced-motion: reduce` — disables all reveal/marquee/hover-lift transitions.
- Animate compositor-friendly properties only: `transform`, `opacity`, `filter` (sparingly, used on reveal blur).
- Reveal duration 480ms, sibling stagger 60ms via `--reveal-delay` CSS var set inline.
- No looping animations in any hero per change-plan §3.
- Hover lifts: 4-8px translateY + shadow upgrade. No bouncy easing.

## 12. Phase 2 mirror plan (referenced, not built in this phase)

Phase 2 lives in `wp-fix/build_native_<page>.py` scripts following the existing pattern (`build_native_academy.py`, `build_native_events.py`). The mirror contract:

| Layer | HTML prototype | Elementor mirror |
|-------|----------------|-------------------|
| Tokens | `tokens.css` custom properties | Site Settings → Global Colors + Custom CSS injected at kit level |
| Components | One CSS file + reusable HTML | `build_<component>(props)` Python function emitting widget tree |
| Layouts | `index.html`, `media-ai.html` | `build_native_home.py`, `build_native_media_ai.py` composing component fns |
| Reveal | `reveal.js` IntersectionObserver | Elementor native "Fade In Up" entrance, fallback to page-level Custom CSS hook |
| Class hooks | `.e-hero`, `.e-floating-card`, etc. | Builder sets `_css_classes` so the same component CSS applies |

Three known limits to flag at Phase 2 kickoff:
1. Subgrid / advanced CSS Grid → flatten to nested Elementor flex containers.
2. Custom hover beyond translateY+shadow → use Elementor hover settings or kit-level Custom CSS.
3. Reveal blur effect → Elementor's "Fade In Up" entrance is close; if not, inject the original `reveal.js` hooks via a single page-level Custom HTML widget.

## 13. Phase 1 deliverables

- [ ] `wp-adtv-new/assets/css/{tokens,base,layout}.css`
- [ ] `wp-adtv-new/assets/css/components/*.css` (9 files)
- [ ] `wp-adtv-new/assets/js/{nav,reveal,faq}.js`
- [ ] `wp-adtv-new/index.html` complete
- [ ] `wp-adtv-new/media-ai.html` complete
- [ ] `wp-adtv-new/README.md` (preview instructions, Phase 2 plan reference)
- [ ] `wp-adtv-new/lint.sh` banned-word guard
- [ ] `wp-adtv-new/assets/img/` populated with the specific files referenced

## 14. Out of scope (named explicitly)

- Learn More ADM, Events, Watch pages → Phase 1.5 (separate spec)
- Elementor builders → Phase 2 (separate spec, after HTML approved)
- PayTrace / GHL / Lightspeed integrations → not website scope per §10
- Avatar/voice clone (HeyGen, 11 Labs) → ADTV team
- Final Lori copy → handled when she sends rewrites; placeholders are the contract

## 15. Source docs

- `ADTV_Website_Change_Plan.md` (2026-04-29) — copy/CTA/page structure source of truth
- `_live4.html` — current site reference (for what we're replacing)
- `wp-export/pages/<id>_<slug>.elementor.json` — current Elementor structure (for Phase 2 mirroring)
- `wp-export/media/files/` — image asset library

---

*End of spec. All design decisions reviewed and approved with user 2026-04-30.*

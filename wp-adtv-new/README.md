# wp-adtv-new — ADTV Phase 1 redesign prototype

Static HTML/CSS/JS redesign of the American Dream Media WordPress site.

**Direction:** Light Luxury / Modern Editorial.
**Spec:** [`docs/superpowers/specs/2026-04-30-adtv-redesign-design.md`](../docs/superpowers/specs/2026-04-30-adtv-redesign-design.md)
**Source change plan:** [`ADTV_Website_Change_Plan.md`](../ADTV_Website_Change_Plan.md)

## What's here

| Path | Purpose |
|---|---|
| `index.html` | Home — Path A primary entry + Path B secondary lead |
| `media-ai.html` | Media AI ($99/mo) — primary conversion page |
| `assets/css/tokens.css` | Design tokens — preserved from current site, locked for Phase 2 |
| `assets/css/base.css` | Reset, typography, buttons, pills, prefers-reduced-motion |
| `assets/css/layout.css` | Container / section / grid / cluster / tagline-strip |
| `assets/css/components/*.css` | 9 component modules — header, footer, hero, floating-card, platform-grid, promo-block, testimonial, faq, reveal |
| `assets/js/{nav,reveal,faq}.js` | Drawer, IntersectionObserver reveal, accordion |
| `assets/img/*` | Real assets pulled from `wp-export/media/files/` |
| `lint.sh` | Banned-word guard |

## Preview

No build step. Open the file directly or serve the prototype root with any static server:

```bash
cd wp-adtv-new
python -m http.server 8000
# → http://localhost:8000/index.html
# → http://localhost:8000/media-ai.html
```

## Lint (banned-word guard)

```bash
./wp-adtv-new/lint.sh
```

Greps the prototype for forbidden phrases per change-plan §1:
- `Apply Now`
- `Become a Host`
- `Casting`
- `AD Academy` (old program name; now `Media AI`)

Exits non-zero on any match. Run after every edit.

## Copy convention

- Change-plan exact wording everywhere it's specified (CTAs, brand strings, banned phrases).
- Lori-owned copy is rendered as `<p data-copy="lori">[LORI — context]</p>` so it's visible
  in client review and trivially `grep`-able when she sends rewrites.
- `data-stub` on `<a>` tags marks links that don't have a target page yet (deferred to Phase 1.5 — Learn More ADM, Events, Watch).

## Design language summary

- **Color:** `#057EC0` brand on a light off-white surface. Used as accent, never as flood.
- **Type:** Bebas Neue (display) + Lato (body) + Roboto Slab (pull-quotes only).
- **Shadows:** soft layered drop-shadows on cards. No heavy/dark shadows.
- **Motion:** transform/opacity/filter only. Reveal-on-scroll blur-fade, 480ms, 60ms sibling stagger. Honors `prefers-reduced-motion`.
- **Hover:** 4-8px translateY + shadow upgrade. No bouncy easing.

## Component class hooks (Phase 2 contract)

Every component has a stable class hook so the same CSS works in both the HTML prototype
and the Elementor mirror:

| Pattern | Hook |
|---|---|
| Header | `.e-header` |
| Footer | `.e-footer` |
| Hero | `.e-hero`, `.e-hero--home`, `.e-hero--media-ai` |
| Floating card | `.e-floating-card`, `.e-floating-card--member/value/quote/clip` |
| Platform grid | `.e-platform-grid`, `.e-platform-tile` |
| Promo block | `.e-promo`, `.e-promo--ink/soft/cta-band` |
| Testimonials | `.e-testimonial`, `.e-pullquote` |
| FAQ accordion | `.e-faq` (with `data-e-faq="single"`) |
| Reveal-on-scroll | `.adtv-reveal` |

In Phase 2, the Elementor builder scripts in `wp-fix/build_native_<page>.py` set
`_css_classes` on each widget so the same component CSS applies.

## What's deferred

- **Phase 1.5:** `learn-more.html`, `events.html`, `watch.html` — reuse Phase 1 components.
- **Phase 2:** Elementor builder scripts in `wp-fix/`. Mirrors HTML 1:1 except for:
  - Subgrid → flatten to nested Elementor flex containers
  - Custom hover beyond translateY+shadow → kit Custom CSS
  - Reveal blur effect → Elementor "Fade In Up" entrance, fall back to page-level Custom HTML for the original observer
- **Final copy:** Lori-owned. `[LORI ...]` markers are the contract.
- **Integrations:** PayTrace / GHL / Lightspeed / 11 Labs / HeyGen — out of website scope per change-plan §10.

## Source-of-truth hierarchy

1. `ADTV_Website_Change_Plan.md` — copy/CTA/page structure
2. `docs/superpowers/specs/2026-04-30-adtv-redesign-design.md` — layout/component spec
3. This prototype — visual implementation
4. `wp-fix/build_native_*.py` (Phase 2) — final Elementor mirror

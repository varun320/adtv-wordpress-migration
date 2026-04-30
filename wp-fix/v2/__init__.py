"""ADTV Phase 2 — Elementor mirror of the wp-adtv-new prototype.

This package builds Elementor _elementor_data JSON for the new design.

Strategy (Phase 2.0 — pragmatic mirror):
  - One Elementor section per prototype section (so editors can drag-reorder).
  - Inside each section, an HTML widget holding the prototype's section markup.
  - All component CSS from wp-adtv-new/assets/css/* injected at page level via
    Elementor's `_page_settings` page custom CSS, so the same hooks resolve.
  - Stable class hooks (.e-hero, .e-floating-card, etc.) match the prototype.

Phase 2.5 (future) will convert each HTML widget back to native Elementor widgets
using the existing build_native_*.py builder pattern, one section at a time.
"""

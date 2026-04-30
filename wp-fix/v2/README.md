# wp-fix/v2 — Phase 2 Elementor mirror

Mirrors the static `wp-adtv-new/` prototype into Elementor `_elementor_data` JSON.

## Approach (Phase 2.0 — pragmatic mirror)

- One Elementor section per prototype `<section>` block, full-width.
- Each section contains a single Elementor HTML widget holding the section's
  raw markup from the prototype.
- Header + drawer become the top section. Footer becomes the bottom section.
- All component CSS from `wp-adtv-new/assets/css/*` is concatenated and emitted
  as a separate `*.custom_css.css` file. The deployer must paste that into the
  Elementor page's "Custom CSS" panel (Page Settings → Advanced → Custom CSS),
  or set it as kit-level Custom CSS for site-wide application.
- Every `assets/img/<name>` reference is rewritten to the live WP media library
  URL by `img_rewrite.py` so images resolve when injected into the WP install.

## Files

| Path | Purpose |
|---|---|
| `v2/__init__.py` | Package marker |
| `v2/widgets.py` | `section()`, `column()`, `html_widget()`, `section_with_html()` |
| `v2/extract.py` | Slice prototype HTML into top-level `<main>` blocks |
| `v2/img_rewrite.py` | Rewrite prototype image paths → WP media library URLs |
| `v2/css_inject.py` | Concatenate prototype CSS in load order |
| `build_v2_home.py` | Composes Home page Elementor JSON + Custom CSS |
| `build_v2_media_ai.py` | Composes Media AI page Elementor JSON + Custom CSS |

## Outputs

```
wp-fix/v2_pages/
├── v2_home.elementor.json        # 15 sections (chrome + 13 main + footer)
├── v2_home.custom_css.css        # ~51 KB (kit + components)
├── v2_media_ai.elementor.json    # 11 sections
└── v2_media_ai.custom_css.css    # ~53 KB
```

## Build

```bash
cd wp-fix
python build_v2_home.py
python build_v2_media_ai.py
```

## Deploy (manual, user-driven)

Use the `adtv-elementor` MCP. Recommended: push to **draft** pages first,
not the live home / academy pages.

1. Create or pick a draft page in WP admin.
2. Push the Elementor data:
   ```
   mcp__adtv-elementor__update_page_from_file(
     page_id=<DRAFT_ID>,
     file_path="wp-fix/v2_pages/v2_home.elementor.json"
   )
   ```
3. Open the draft in WP admin → Edit with Elementor → Page Settings →
   Advanced → Custom CSS → paste the contents of `v2_home.custom_css.css`.
4. Save draft, preview in browser.

For Media AI, same but with `v2_media_ai.*` files.

Once approved, the existing pages can be repointed by repeating the same
update against their real IDs (Home = 15, Academy = 22). The change plan §4
also requires renaming the Academy page to "Media AI" and updating its slug.

## Phase 2.5 (future) — native widget conversion

Replace each HTML widget with native Elementor widgets (heading / text-editor /
button / icon-list / accordion / image), using the existing pattern from
`build_native_academy.py`. The component class hooks (`.e-floating-card`,
`.e-host`, etc.) stay identical, so the same Custom CSS continues to work.

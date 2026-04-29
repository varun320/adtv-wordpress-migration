# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A **content mirror + tooling** for the live WordPress/Elementor site **American Dream TV**, not application source.

- Live site: `https://1.josh.wpfarmpowered.com/adtv` (admin: `/wp-admin/`)
- Stack on the server: Hello Elementor 3.4.7, Elementor Pro 4.0.3, Jeg Elementor Kit 3.1.0, MetForm 4.1.3
- Two custom MCP plugins are active there (`mcp-adapter`, `wordpress-mcp`, `elementor-mcp`) — they expose the site over MCP (see "MCP servers" below).

There is no build/lint/test pipeline. The "code" is three Python 3 scripts under `wp-export/` that pull the live site through the WP REST API.

## Refresh the local export

From repo root:

```bash
cd wp-export
python _dump.py     # WP REST collections + site metadata -> content/, discovery/
python _media.py    # download binaries listed in media/_manifest.json (skips cached)
python _split.py    # one file per page/post/template + parsed _elementor_data
```

`_dump.py` paginates through `/wp/v2/{pages,posts,elementor_library,media,...}` with `context=edit` and writes raw JSON. `_split.py` then explodes each item to `pages/<id>_<slug>.json` plus `<id>_<slug>.elementor.json` (the parsed `_elementor_data` tree — that's where the actual page layout lives, not in `content.rendered`).

All three scripts use the same hard-coded `BASE`, `USER`, `PW`, and a real-browser `User-Agent` (Cloudflare returns **error 1010** for default Python UA — keep the UA header).

## Credentials

Two copies exist and must stay in sync:

- `.env` — keys `URL`, `EMAIL`, `PASSWORD`, `APPLICATION_PASSWORD`. Not yet read by the scripts; treat as the source of truth.
- `wp-export/_dump.py` and `wp-export/_media.py` — inline values. If you rotate creds, update both.

WordPress's REST API rejects the regular login `PASSWORD` — only `APPLICATION_PASSWORD` (24 chars, 6 groups of 4) authenticates `/wp/v2/*`. Do not paste the regular password into scripts.

## MCP servers (user scope)

Configured globally in `~/.claude.json`, **not** in this repo. They become active only after restarting Claude Code.

| Name | Type | Endpoint | Auth |
| --- | --- | --- | --- |
| `adtv-wordpress` | http | `…/adtv/wp-json/wp/v2/wpmcp/streamable` | JWT Bearer (expires **2026-05-28**) |
| `adtv-elementor` | stdio | `npx -y elementor-mcp` | Basic Auth (`WP_APP_USER` + `WP_APP_PASSWORD`) |

The JWT is scoped to the `wpmcp/streamable` endpoint only; it does **not** authenticate plain `/wp/v2/*` calls. Use the application password for those.

When the MCPs are loaded, prefer them over hand-rolled REST calls — `mcp__adtv-elementor__download_page_to_file` and the `wp_*` tools cover most CMS work.

## Data layout (after export)

- `wp-export/content/` — raw paginated REST collections (`pages.json`, `posts.json`, `media.json`, …)
- `wp-export/discovery/` — site shape: `themes.json`, `plugins.json`, `block-types.json`, `settings.json`, etc. Useful for diffing the server config.
- `wp-export/pages/<id>_<slug>.elementor.json` — **the canonical page source**. Editing `content.rendered` does nothing on re-import; Elementor reads `_elementor_data`.
- `wp-export/media/files/` — binaries, prefixed with WP id so duplicates (slug + `-1` resizes) don't collide.
- `wp-export/media/_manifest.json` — drives `_media.py`.

Pages currently published: `home` (15), `become-a-host` (21), `academy` (22), `events` (23), `watch` (24), `adtv-footer` (104, used as global footer). Header lives in `elementor_library` as `adtv-header` (138).

## Limits of the export

- Theme + plugin PHP is not reachable via REST. To reproduce the site, reinstall the plugins listed in `discovery/plugins.json` from WordPress.org / Elementor.
- Anything stored outside the Media Library or outside `wp_*` REST scope (custom tables, options, transients) is not captured.
- `/wp/v2/global-styles` returns 404 on this install — Elementor stores its kit in `elementor_library` instead (`default-kit`, id 7).

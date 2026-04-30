#!/usr/bin/env bash
# ADTV Phase 1 — banned-word guard.
# Run from project root: ./wp-adtv-new/lint.sh
# Spec: docs/superpowers/specs/2026-04-30-adtv-redesign-design.md §10
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"

# Forbidden site-wide per change-plan §1:
#   "Apply Now"      — application/casting framing
#   "Become a Host"  — replaced with "Learn More About American Dream Media"
#   "Casting"        — banned framing ("casting event" etc.)
#   "AD Academy"     — old name for the $99/mo program; now "Media AI"
PATTERNS='(Apply Now|Become a Host|Casting|AD Academy)'

if grep -RInE --color=always \
    --include='*.html' --include='*.md' --include='*.css' --include='*.js' \
    --exclude='README.md' \
    --exclude='lint.sh' \
    --exclude-dir='__pycache__' \
    "$PATTERNS" "$ROOT"; then
  echo
  echo "BLOCKED: banned wording present (see matches above)."
  exit 1
fi

echo "OK: no banned wording in $ROOT"

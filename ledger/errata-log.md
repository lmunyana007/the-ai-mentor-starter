---
name: Structured Errata to Regression Log
type: errata
tags: errata, regression, polling, anti-slop-rule, unicode
updated: 2026-12-29
---

# Errata -> Regression Log

Whenever a subtle mistake slips past an initial pass, log it here **and** convert the failure class into one deterministic check so it cannot recur silently.

---

## ERR-001: Unguarded Client Polling Loop Drained CPU in Background Tabs
- **Trigger:** An agent added a `setInterval(() => fetch('/api/status'), 2000)` dashboard updater without checking page visibility.
- **Root Cause:** The prompt asked for "live status updates" and did not explicitly guard tab lifecycle; single-pass review missed the background resource leak.
- **Fix Applied:** Added `document.hidden` / `visibilitychange` pause-and-resume guard to the polling loop.
- **Deterministic Regression Added:** `check_anti_slop_rule()` in `tools/preflight.py` now fails with exit code `1` whenever `setInterval(` appears in `.js`/`.ts`/`.html` without a visibility lifecycle check.

## ERR-002: Parallel `_v2` File Left Next to Broken Original
- **Trigger:** During a refactor, an agent created `parser_v2.py` while leaving broken `parser.py` in place; a subsequent session patched `parser.py` by mistake.
- **Root Cause:** Defensive copy-paste refactoring instead of clean in-place replacement.
- **Fix Applied:** Deleted obsolete original, consolidated into a single canonical module.
- **Deterministic Regression Added:** `check_anti_slop_rule()` in `tools/preflight.py` now flags stray `.bak`, `.backup`, `_v2.`, `_new.`, and `_old.` files outside `archive/` and `scratch/`.

## ERR-003: Invisible Zero-Width Characters Copied Into Config/Markdown
- **Trigger:** Copy-pasted text introduced `U+200B` (zero-width space) into a YAML/Markdown deliverable, breaking downstream parsing.
- **Root Cause:** Invisible codepoints look identical to clean text in standard editors.
- **Fix Applied:** Stripped invisible characters cleanly.
- **Deterministic Regression Added:** `check_unicode_hygiene()` in `tools/preflight.py` scans all text deliverables for zero-width markers, bidi overrides, and Unicode tag blocks.

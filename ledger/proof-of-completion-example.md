---
name: Example Proof-of-Completion Entry
type: ledger
tags: proof-of-completion, verification, preflight, example
created: 2026-12-29
---

# Proof-of-Completion Ledger (Example Entry)

This redacted example shows the minimum bar required before an agent may report a non-trivial task as complete.

## Task
Add automated Anti-Slop Rule polling check and Markdown link validator to `tools/preflight.py`.

## Done Criteria (Defined Before Editing)
1. `tools/preflight.py` detects any `.js`/`.html` file containing `setInterval(` without a page-visibility guard (`document.hidden`, `visibilitychange`, or `visibilityState`).
2. `tools/preflight.py` detects broken relative Markdown links outside fenced code blocks.
3. Running `python3 tools/preflight.py` and `python3 tools/preflight.py --json` against the repo exits `0` with all 6 checks passing.

## Verification Evidence
- Command: `python3 tools/preflight.py`
  - Exit status: `0`
  - Result: `Preflight Summary: 6 passed, 0 failed (exit 0)`
- Command: `python3 tools/preflight.py --json`
  - Exit status: `0`
  - Result: `"ok": true, "passed": 6, "failed": 0`
- Negative test (temporary fixture with unguarded `setInterval` removed after verification):
  - Exit status: `1` (`[FAIL] anti-slop-rule`)

## Follow-Up
None. Changes verified cleanly in place with zero stray files.

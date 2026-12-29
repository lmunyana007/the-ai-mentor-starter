---
name: proof-of-completion
description: Enforce concrete Done Criteria, verifiable execution proof, and the Errata -> Regression loop before marking any non-trivial task complete.
---

# Proof-of-Completion & Errata -> Regression Loop

Never mark a task "done" based on intent or partial edits. An agent that edits a file without verifying runtime behavior is guessing.

## 1. Define Done Criteria Up Front
Before writing code or changing configuration, state 2–4 objective pass/fail checks (e.g., exit code `0` from `tools/preflight.py`, specific test passing, exact CLI output verified).

## 2. Capture Verifiable Proof
Before reporting completion, run and record concrete proof:
- Command executed and exit code (`0`)
- Relevant output snippet or diff check
- `python3 tools/preflight.py` passing with `0 failed`

## 3. Close the Errata -> Regression Loop
Whenever a human reviewer or verification step catches a mistake (a broken assumption, edge case, or recurring anti-pattern):
1. Fix the root cause cleanly in place.
2. Append a structured entry to `ledger/errata-log.md` capturing:
   - **Trigger:** What exact action or input caused the failure
   - **Root Cause:** Why it slipped past the initial pass
   - **Deterministic Prevention:** What check was added to `tools/preflight.py` or a test so this class of bug cannot recur silently.
3. Re-run `python3 tools/preflight.py` to confirm the new guard is active and passing.

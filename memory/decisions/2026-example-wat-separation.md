---
name: Separate Probabilistic Reasoning From Deterministic Verification (WAT)
type: decision
tags: architecture, wat, preflight, reliability, determinism
created: 2026-12-29
status: active
---

# Decision: Separate Probabilistic Reasoning From Deterministic Verification (WAT)

## Context
Asking an LLM to write code, audit its own diffs, verify syntax, check for leaked credentials, and catch invisible Unicode characters inside a single prompt led to silent misses as context windows grew.

## Decision
Adopt the 3-layer **WAT** separation:
1. **Workflows & Skills (Markdown):** Human-readable SOPs and review rubrics.
2. **Agents (LLM):** Planning, code authoring, ambiguity resolution, and adversarial review.
3. **Tools (`tools/*.py`):** Zero-dependency Python scripts with deterministic pass/fail exit codes (`tools/preflight.py`, `tools/memory_recall.py`).

## Alternatives Considered
- **Prompt-only checklists inside `AGENTS.md`:** Rejected because models skip checklist items under long-context pressure.
- **Heavy third-party framework wrapper:** Rejected to avoid dependency lock-in and keep the harness readable in 5 minutes.

## Consequences
Every recurring failure class caught in review gets promoted into `tools/preflight.py` (see `ledger/errata-log.md`) rather than just adding another paragraph of prose to `AGENTS.md`.

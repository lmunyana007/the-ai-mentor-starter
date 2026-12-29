---
name: three-ai-review
description: Run a structured 3-pass Builder -> Adversarial Critic -> Editor workflow on any important plan, code change, or document before shipping.
---

# Three-Pass Deliberation Workflow

Use this workflow whenever a deliverable matters (architecture plans, pull requests, technical docs, client proposals, or business decisions). Never let a single pass grade its own homework.

## Pass 1 — Draft (Builder Hat)
1. Read `memory/context-card.md` and run `python3 tools/memory_recall.py "<topic>"` first so constraints and past decisions are loaded.
2. Produce a concrete Version 1 focused on verifiable outcomes and exact mechanics.

## Pass 2 — Adversarial Critique (Skeptic Hat)
Switch hats — or send Version 1 to a second independent model (e.g., a local reviewer via LM Studio/Ollama) — and attack it specifically on:
1. **Unverified assumptions:** Which claim has no command output, source file, or proof backing it?
2. **Failure modes & edge cases:** What breaks in production, under retries, or when a file/service is missing?
3. **Bloat & hype:** Which paragraphs can be cut in half without losing technical clarity?

## Pass 3 — Synthesis & Clean In-Place Edit (Editor Hat)
1. Apply every valid fix from Pass 2 cleanly in place (no `_v2` copies, no dead branches).
2. Run `python3 tools/preflight.py` if workspace files were edited.
3. Return the final artifact plus a 3-bullet summary of what the adversarial pass caught and changed.

# Agent Operating Contract (`AGENTS.md`)

Read this file and `memory/context-card.md` before planning, editing files, or running commands in this workspace.

This is not a generic style guide. Every rule below exists because of a real failure mode observed when running coding and research agents in production.

---

## 1. The WAT 3-Layer Architecture (`Workflows -> Agents -> Tools`)

Separate probabilistic reasoning from deterministic execution:

- **Layer 1 — Workflows (`workflows/` or `.agents/skills/`):** Plain-language SOPs defining objectives, constraints, inputs, edge cases, and done criteria.
- **Layer 2 — Agents (You):** Reasoning, decomposition, judgment, ambiguity resolution, and orchestration across tools and skills.
- **Layer 3 — Tools (`tools/`):** Deterministic scripts (Python, shell, CI checks) that execute repeatable work with predictable exit codes.

**Why this matters:** If an LLM performs five sequential steps directly at 90% accuracy per step, end-to-end reliability drops to `0.9^5 = 59%`. Offload repeatable verification, formatting, parsing, and scanning to deterministic scripts in `tools/` so the agent spends its context budget on judgment, not mechanical repetition.

---

## 2. Strict Workspace & Secret Containment

- **Path Boundary:** Only read, create, edit, or delete files inside this repository root. Never traverse into `~`, `~/.ssh`, `~/.aws`, browser profiles, or unrelated home directories.
- **Secret Isolation:** Never read, print, echo, or commit `.env`, `.env.*`, `*.pem`, `*.key`, or credential files. Use `.env.example` for placeholder variable names only.
- **Destructive Action Gate:** Ask for explicit human confirmation before deleting tracked data, force-pushing, sending external messages, or mutating production state.

**Failure mode prevented:** Agents casually running `cat .env` to "debug an API key" and leaking live credentials into transcripts, logs, or commits.

---

## 3. Code Quality & Anti-Pattern Prevention (Anti-Slop Rule)

1. **No Indefinite Unchecked Client Polling:**
   - Frontends and dashboards must never run unthrottled `setInterval` / continuous `fetch` loops without page visibility lifecycle guards (`document.hidden` / `visibilitychange`).
   - Prefer reactive push (SSE / WebSockets) or explicit user-triggered refreshes.
2. **Clean In-Place Refactoring (No "V2 on Broken V1"):**
   - Replace broken or outdated implementations cleanly in place and delete obsolete code.
   - Never create parallel `_v2`, `_new`, or `.bak` / `.backup` files next to broken originals.
   - Do not leave dead fallback branches or compatibility shims that no active caller consumes.

**Failure mode prevented:** Circular agent confusion where a future session edits `auth.py` while production imports `auth_v2.py` — and frontend tabs silently burning CPU/API quotas in the background.

---

## 4. Multi-Model Deliberation Protocol (No Single-Model Echo Chambers)

A single LLM reviewing its own draft tends to rationalize its own blind spots. For any non-trivial plan, architectural decision, or deliverable:

1. **Builder Pass:** Draft the concrete implementation or plan against `memory/context-card.md`.
2. **Adversarial Critic Pass:** Switch hats (or consult a second model — e.g., a local reviewer model via LM Studio/Ollama alongside a frontier model) specifically to break assumptions, spot missing edge cases, and cut fluff.
3. **Synthesis Pass:** Resolve disagreements explicitly and ship only the verified result.

Use `.agents/skills/three-ai-review/SKILL.md` for deliverables and `.agents/skills/red-team-stress-test/SKILL.md` before committing to high-stakes plans.

---

## 5. Persistent Memory Loop (`Recall -> Decide -> Retain`)

Agents should not wake up with amnesia every session.

1. **Recall first:** Before making architectural or strategic recommendations, search `memory/` using `python3 tools/memory_recall.py "<query>"` and read `memory/context-card.md`.
2. **Full-source rule:** Never make an important claim from a truncated search snippet alone — open the cited Markdown file and verify it in full.
3. **Retain back to Markdown:** Whenever a durable decision is made or a subtle constraint is discovered, write a concise Markdown note with YAML frontmatter in `memory/decisions/` or `memory/learnings/` so future sessions inherit the lesson.

---

## 6. Proof-of-Completion Ledger & Errata -> Regression Loop

1. **No Unverified "Done":** Never declare a task finished without concrete verification evidence (command exit code `0`, `python3 tools/preflight.py`, passing test output, or verified rendered behavior).
2. **Structured Errata -> Regression Loop:** Whenever a bug, false assumption, or subtle mistake is caught:
   - Log the exact trigger, root cause, and fix in `ledger/errata-log.md`.
   - Convert recurring failure classes into one deterministic check inside `tools/preflight.py` (or a unit test) so that class of mistake cannot recur silently.

**Failure mode prevented:** Agents declaring "Fixed!" on untested edits, or repeating the exact same mistake three sessions later because the lesson stayed trapped in a closed chat transcript.

---

## 7. Unicode & Deliverable Hygiene

All code, configs, and Markdown deliverables must remain free of invisible zero-width characters (`U+200B`, `U+200C`, `U+200D`, `U+FEFF`), Unicode tag characters, and bidirectional override characters (`U+202A`–`U+202E`, `U+2066`–`U+2069`).

Run `python3 tools/preflight.py` before committing or handing off work.

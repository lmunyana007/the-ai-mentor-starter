# Architecture: WAT (`Workflows -> Agents -> Tools`)

This document explains *why* this workspace is structured the way it is, how the open-core loops fit together, and how this starter edition maps to the full production harness.

---

## The Core Problem

Most AI setups fail in one of three predictable ways:

1. **Context Amnesia:** Every new chat starts from zero. Preferences, constraints, and past lessons vanish the moment a thread closes.
2. **Compounding Probabilistic Error:** Asking an LLM to remember rules, write code, format files, verify links, and check for secrets all in one unstructured prompt degrades fast (`0.9^5 = 59%` end-to-end reliability across 5 steps).
3. **Self-Grading Blind Spots:** The same model that wrote a flawed plan or broken file is asked "looks good?" and cheerfully agrees.

---

## The WAT 3-Layer Loop

```text
+-------------------------------------------------------------------+
|  LAYER 1: WORKFLOWS & SKILLS (Plain-Markdown SOPs)                |
|  AGENTS.md  |  .agents/skills/*  |  memory/context-card.md        |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|  LAYER 2: AGENT ORCHESTRATION (Judgment + Deliberation)           |
|  Recall Memory -> Plan -> Execute -> Adversarial Critique         |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|  LAYER 3: DETERMINISTIC TOOLS (Stdlib / Verifiable Code)          |
|  tools/preflight.py  |  tools/memory_recall.py  |  tests/         |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|  PROOF-OF-COMPLETION & ERRATA -> REGRESSION LOOP                  |
|  Pass? -> Ship with proof.                                        |
|  Fail? -> Fix -> Log in ledger/errata-log.md -> Add check to L3.  |
+-------------------------------------------------------------------+
```

### Why Plain Markdown + Zero-Dependency Python?

- **Tool-agnostic:** Works identically in Claude Code, Cursor, Codex, Windsurf, Antigravity, or any CLI agent that can read files and run shell commands.
- **Git-trackable:** Decisions, learnings, and errata live as readable Markdown diffs — never locked inside a proprietary SaaS database.
- **Zero lock-in:** Both `tools/preflight.py` and `tools/memory_recall.py` use only the Python 3 standard library.

---

## How the Loops Compound Over Time

### 1. Memory Loop (`Recall -> Decide -> Retain`)
Before starting non-trivial work, run:

```bash
python3 tools/memory_recall.py "security"
```

Relevant Markdown notes from `memory/` and `ledger/` are ranked and surfaced. When you make a new architectural call, save a short note in `memory/decisions/` using YAML frontmatter. Over weeks, your workspace stops repeating solved debates.

### 2. Proof-of-Completion & Errata -> Regression Loop
An agent cannot mark work complete on vibes alone. Every non-trivial change runs through:

1. Explicit **Done Criteria** defined up front.
2. Deterministic verification (`python3 tools/preflight.py` + targeted tests).
3. If an error slips through and gets caught in review, log it in `ledger/errata-log.md` **and** add a deterministic rule or check so that entire error class is caught automatically next time.

### 3. Multi-Model / Multi-Hat Deliberation
Instead of trusting a single pass:
- **Pass 1 (Builder):** Draft the solution against constraints.
- **Pass 2 (Adversarial Critic):** Attack weak assumptions, unverified claims, and scope bloat.
- **Pass 3 (Editor):** Apply only valid fixes cleanly in place.

---

## Starter Edition vs. Full Production Harness

This repository is the **open-core starter edition** — intentionally minimal, readable in 5 minutes, and immediately useful on its own.

In day-to-day production, this same WAT foundation scales into a full multi-model agentic operating system:

| Capability | Open-Core Starter (This Repo) | Full Production Harness |
|---|---|---|
| **Operating Contract** | `AGENTS.md` + `memory/context-card.md` | Layered global + project rules, domain personas, and automated context budgeting |
| **Deterministic Gate** | `tools/preflight.py` (6 stdlib checks) | Expanded preflight + automated regression evals + golden retrieval test suites |
| **Memory & Recall** | Plain-Markdown files + `tools/memory_recall.py` | Full Obsidian vault integration, SQLite FTS5 BM25 hybrid index, MCP memory server, and automated `SessionStart` / `PreCompact` / `SessionEnd` hooks |
| **Multi-Model Deliberation** | Manual 3-pass & red-team skills | Automated local + frontier LLM council router (LM Studio + Ollama + cloud models deliberating & cross-checking programmatically) |
| **Security & Isolation** | Path rules + `.gitignore` + secret pattern scanner | Hardened read-only Docker/VM sandbox boundaries (`cap_drop: ALL`, masked `.env`), pre-tool deterministic safety hooks, and isolated browser execution |
| **Domain Pipelines** | Extensible skill/tool scaffold | Specialized production pipelines (visual/multimodal calibration harnesses, trend radars, and domain workflows) |

Everything in this repo works standalone under the MIT License with zero external dependencies. If you ever want to see the full production harness, custom multi-model setups, or consulting architecture built on top of these principles, it lives at [theaimentor.net](https://theaimentor.net).

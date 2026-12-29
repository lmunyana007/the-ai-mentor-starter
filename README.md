# WAT Agent Harness Starter

A zero-dependency open-core starter for running coding and research agents with discipline: **Workflow -> Agent -> Tool** separation, an opinionated `AGENTS.md`, plain-Markdown memory recall, a Proof-of-Completion ledger, and a runnable Python preflight gate.

No frameworks to install. No vector database. Just Python 3 stdlib, Markdown, and real guardrails against the failure modes that make agents drift.

---

## Try It in 60 Seconds

Clone the repo and run the deterministic preflight checker and memory recall tool immediately:

```bash
git clone https://github.com/lmunyana007/the-ai-mentor-starter.git
cd the-ai-mentor-starter

# 1. Run the deterministic preflight gate (checks syntax, secrets, Unicode watermarks, Anti-Slop Rule, links)
python3 tools/preflight.py

# 2. Query plain-Markdown workspace memory before starting a task
python3 tools/memory_recall.py "polling"
```

Sample output from `python3 tools/preflight.py`:

```text
[PASS] workspace-structure  All required core files and .gitignore secret guards present
[PASS] python-syntax        2 Python file(s) parsed cleanly (ast.parse)
[PASS] unicode-hygiene      Zero invisible watermarks or bidi override characters found
[PASS] anti-slop-rule       Zero stray .bak/_v2 files and zero unguarded setInterval loops
[PASS] secret-scan          Zero hardcoded API key or private key patterns detected
[PASS] markdown-links       All local relative Markdown links resolved cleanly

Preflight Summary: 6 passed, 0 failed (exit 0)
```

---

## Why `AGENTS.md` Is Built This Way

Most `AGENTS.md` files are vague wishlists (*"write clean code, be helpful"*). Models ignore generic platitudes the moment context gets long.

Every section in [`AGENTS.md`](AGENTS.md) targets a concrete failure mode:

| Rule in `AGENTS.md` | Real Failure Mode It Prevents | Enforcement Mechanism |
|---|---|---|
| **WAT 3-Layer Separation** | Probabilistic accuracy compounding downward across steps (`0.9^5 = 59%`) | Offload repeatable checks & transforms to deterministic scripts in `tools/` |
| **Workspace & Secret Containment** | Agents reading `.env` or `~/.ssh` while debugging and leaking secrets into logs/commits | Explicit path boundary + `.gitignore` + `secret-scan` in `tools/preflight.py` |
| **Anti-Slop Rule** | Parallel `_v2` / `.bak` clutter causing circular edits; unguarded `setInterval` loops draining CPU/quotas | In-place refactoring rule + automated `anti-slop-rule` check in `tools/preflight.py` |
| **Multi-Model Deliberation** | Single-model echo chambers rationalizing their own blind spots | Structured Builder -> Adversarial Critic -> Editor passes in `.agents/skills/` |
| **Proof-of-Completion & Errata Loop** | Agents declaring "Done!" without proof, or repeating the same bug three sessions later | Done criteria + `ledger/errata-log.md` -> promote recurring bugs into `tools/preflight.py` |
| **Plain-Markdown Recall / Retain** | Session amnesia forcing you to re-explain voice, constraints, and past architecture calls | `memory/context-card.md` + YAML-frontmatter notes queried via `tools/memory_recall.py` |
| **Unicode & Watermark Hygiene** | Invisible zero-width spaces (`U+200B`, `U+FEFF`) or bidi overrides slipping into code/configs | Automated `unicode-hygiene` scanner in `tools/preflight.py` |

See [`ARCHITECTURE.md`](ARCHITECTURE.md) for the full system diagram and how the loops compound.

---

## Repository Layout

```text
the-ai-mentor-starter/
├── AGENTS.md                                      # Core agent operating contract (rules + failure-mode rationale)
├── ARCHITECTURE.md                                # WAT 3-layer diagram + Starter vs. Full Harness breakdown
├── CHANGELOG.md                                   # Versioned evolution of the starter harness
├── tools/
│   ├── preflight.py                               # Zero-dependency deterministic verification gate (6 checks, --json)
│   └── memory_recall.py                           # Zero-dependency plain-Markdown memory & ledger search tool
├── .agents/skills/
│   ├── three-ai-review/SKILL.md                   # 3-pass Draft -> Red-Team Critic -> Editor workflow
│   ├── proof-of-completion/SKILL.md               # Done-criteria verification + Errata -> Regression loop
│   └── red-team-stress-test/SKILL.md              # 4-pass adversarial stress-test for plans & architecture
├── memory/
│   ├── context-card.md                            # 1-page Context Card (voice, goals, hard boundaries)
│   └── decisions/
│       └── 2026-example-wat-separation.md         # Example YAML-frontmatter decision record
├── ledger/
│   ├── proof-of-completion-example.md             # Concrete filled-in Proof-of-Completion entry
│   └── errata-log.md                              # Example Errata -> Regression entry tied to preflight.py
└── .gitignore                                     # Secret & temp-file protections
```

---

## Daily Workflow With Any Coding Agent

Works with Claude Code, Cursor, Codex, Windsurf, Antigravity, or any agent that reads project files:

1. **Fill out [`memory/context-card.md`](memory/context-card.md)** once (your domain, voice constraints, and hard boundaries).
2. **Start a session** by pointing your agent at the contract:
   ```text
   Read AGENTS.md and memory/context-card.md. Run python3 tools/memory_recall.py "<topic>" before proposing a plan.
   ```
3. **Stress-test big decisions** using `.agents/skills/red-team-stress-test/SKILL.md` or `.agents/skills/three-ai-review/SKILL.md`.
4. **Verify before committing:**
   ```bash
   python3 tools/preflight.py
   ```
5. **Close the loop:** Whenever a subtle bug slips past review, log it in [`ledger/errata-log.md`](ledger/errata-log.md) and add a deterministic check to `tools/preflight.py` so it cannot recur.

---

## About the Full System

This repository is the open-core beginner layer — the `AGENTS.md` operating contract, adversarial review skills, plain-Markdown recall loop, Proof-of-Completion ledger, and a stdlib preflight checker. Everything here is self-contained and MIT-licensed.

In production, this same WAT foundation extends into a fuller harness: automated local + frontier multi-model deliberation councils, containerized read-only sandbox & pre-tool security hooks, an Obsidian + SQLite FTS5 second-brain memory engine with lifecycle hooks, golden regression eval suites, and calibrated multimodal workflows (mapped in [`ARCHITECTURE.md`](ARCHITECTURE.md#starter-edition-vs-full-production-harness)).

Built by **Leandre Munyana**. If you are interested in the full harness, multimodal workflows, or tailored agent architecture for solo builders and small teams, you can find more at [theaimentor.net](https://theaimentor.net).

---

## License

MIT License — see [`LICENSE`](LICENSE).

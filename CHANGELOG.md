# Changelog

All notable changes to the WAT Agent Harness Starter are documented here.

## [0.2.0] - 2026-12-29
### Added
- `tools/preflight.py`: Zero-dependency Python stdlib deterministic verification gate (6 checks: workspace structure, `ast.parse` syntax, Unicode/watermark hygiene, Anti-Slop Rule scanner, secret-pattern guard, local Markdown link checker, plus `--json` output).
- `tools/memory_recall.py`: Zero-dependency plain-Markdown memory & ledger search CLI (`--list`, `--json`, YAML frontmatter parsing).
- `ARCHITECTURE.md`: Full WAT 3-layer system diagram, compounding-loop explanation, and Starter vs. Full Production Harness architecture matrix.
- `.agents/skills/proof-of-completion/SKILL.md` and `.agents/skills/red-team-stress-test/SKILL.md`.
- Concrete filled-in examples: `memory/decisions/2026-example-wat-separation.md`, `ledger/proof-of-completion-example.md`, and `ledger/errata-log.md`.

### Changed
- Rewrote `AGENTS.md` from a short checklist into a complete failure-mode-driven operating contract (WAT 3-layer separation, containment boundaries, Anti-Slop Rule, Multi-Model Deliberation protocol, Proof-of-Completion Ledger, Errata -> Regression loop, Unicode hygiene).
- Rewrote `README.md` to be engineering-first with runnable 60-second verification output and zero sales clutter.
- Moved `templates/context-card.md` to `memory/context-card.md` so all persistent context lives under `memory/`.
- Removed promotional sample assets to keep the repository strictly focused on agent harness engineering.

## [0.1.0] - 2026-12-28
### Added
- Initial open-core workspace scaffold (`AGENTS.md`, `three-ai-review` skill, `context-card.md`, `.gitignore`, MIT `LICENSE`).

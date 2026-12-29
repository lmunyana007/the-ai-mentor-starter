---
name: Workspace Context Card
type: context
tags: context, voice, constraints, goals
updated: 2026-12-29
---

# Context Card (Fill Out Once, Reuse Across Every Session)

Agents read this file alongside `AGENTS.md` at session start so they do not guess your role, technical constraints, or communication style.

## 1. Builder Profile & Stack
- **Owner / Team:** [Your Name or Team]
- **Primary Stack:** [e.g., Python 3, TypeScript, Cloudflare Workers, Docker]
- **Target Audience / Users:** [Who actually uses what you ship]

## 2. Communication & Craft Constraints
- **Tone:** Direct, plain English, evidence-backed, zero buzzwords.
- **Banned Filler:** "elevate", "supercharge", "game-changer", "seamless", "revolutionary".
- **Code Style:** Prefer standard-library solutions over heavy dependencies; refactor cleanly in place.

## 3. Active Priorities (Current 30-Day Window)
- **Priority #1:** [Your single highest-leverage deliverable right now]
- **Non-Goals:** [What the agent must NOT spend time refactoring or building]

## 4. Hard Security & Operational Boundaries
- Never read or print `.env`, SSH keys, or files outside this repository root.
- Never push, deploy, delete tracked data, or send external messages without explicit confirmation.

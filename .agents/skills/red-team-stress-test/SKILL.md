---
name: red-team-stress-test
description: Run a 4-pass adversarial stress test (Premortem, Hidden Assumptions, Contrarian Counter-Case, Kill Criteria) before committing time or capital to a plan or architecture.
---

# 4-Pass Red-Team Stress Test

Use this skill before committing to a major technical architecture, product pivot, or launch plan. The goal is to find fatal flaws on paper when fixes cost minutes instead of weeks.

## Pass 1 — Premortem (Fast-Forward 6 Months)
Assume this plan or system failed completely six months from now. Write the 3 most likely technical, operational, or market root causes of that failure — be specific, not generic.

## Pass 2 — Surface Hidden Assumptions
List the top 5 load-bearing assumptions that *must* be true for this plan to succeed (e.g., API reliability, latency, user behavior, unit economics, maintenance burden). Mark each as **Verified**, **Unverified**, or **Fragile**.

## Pass 3 — Strongest Counter-Case
Steelman the sharpest skeptic's argument against doing this right now. What simpler alternative delivers 80% of the outcome with 20% of the complexity?

## Pass 4 — Concrete Mitigations & Kill Criteria
For every **Fragile** assumption:
1. Define one concrete experiment or deterministic safeguard to de-risk it immediately.
2. Define an explicit **Kill / Pivot Criterion** (a measurable threshold that tells you to stop instead of doubling down on sunk cost).
3. Record the final go / no-go decision in `memory/decisions/`.

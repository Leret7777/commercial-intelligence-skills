---
name: ci-judge-ambition
title: Judge ambition
description: |
  Use when deciding whether a revenue target is too ambitious, realistic or not ambitious enough, and what would have to be true to hit it.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Judge ambition

Says whether the target fits the evidence, and if not, exactly what would have to change.

## Needs

The results of the reality check: expected next year, the gap, free hours, and the routes with today's volumes.

## Method

1. **Best reachable** = expected next year + the most the tested routes could add. A tested route is one that already sells. Assume each can grow to at most twice today's volume, and only within the free hours.
2. **Verdict:**
   - If the route mix can't close the gap: **too ambitious on current evidence**.
   - If best reachable is at least 1.5 times the target: **not ambitious enough**. Suggest a stretch target.
   - Otherwise: **realistic**.
3. **Per-account check.** Revenue per reached account now = last 12 months' revenue ÷ accounts that have interacted with the business. Needed per account = target ÷ the same number. Put the two side by side.
4. **What would have to be true.** For a target that is too ambitious, list each lever with its number: more hours (how many), higher prices (which, by how much), an untested route proven (which, how many sales), or a lower target (what the evidence supports).

The 2-times growth limit and the 1.5-times threshold are settings, not facts. State them in the answer.

## Give back

The verdict in one line, the shortfall or headroom in pounds, the per-account comparison, and the "what would have to be true" list.

## With the engine

The engine's result has `verdict`, `plan.left_after_mix`, `plan.max_extra_from_evidence` and `basket.revenue_per_reached_account_now` / `_needed`. Use those numbers as they are.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

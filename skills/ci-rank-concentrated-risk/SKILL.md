---
name: ci-rank-concentrated-risk
title: Rank risk by where it is concentrated
description: |
  Use when deciding which at-risk accounts matter most, by ranking them on how much revenue their falling experience puts at risk against the target instead of averaging across all accounts.
category: Commercial intelligence: Experience
tags: [commercial-intelligence, experience]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Rank risk by where it is concentrated

An average across all accounts hides a few large ones going wrong. In a business with 15 large accounts, losing one can cost a big share of the target.

## Steps

1. For each account, take its amount and its chance of being lost. Use experience (see **ci-score-experience**) and slide or break (see **ci-slide-or-break**); write the chance as low, medium or high, or a rough percentage if past outcomes support one.
2. **Revenue at risk** = amount × chance of losing it.
3. Show each account's share of the target.
4. Rank by revenue at risk, largest first.

## Give back

The ranked list (account, amount, share of the target, chance, revenue at risk, reason) and the total at risk. Put any single account that is more than a tenth of the target at the top, whatever its chance.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

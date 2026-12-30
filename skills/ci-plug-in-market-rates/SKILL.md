---
name: ci-plug-in-market-rates
title: Plug in market rates
description: |
  Use when prices in a plan are guesses, to replace them with real market rates for each offer or route and see how the plan changes.
category: Commercial intelligence: Learning
tags: [commercial-intelligence, learning]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Plug in market rates

Guessed prices make every route plan uncertain. This replaces them with real ones.

## Sources

Published rate cards, what peers charge, marketplaces and platforms that show prices, job ads for equivalent work (for day rates), sponsorship and partnership rates creators have published, and the business's own past invoices.

## Steps

1. List every price marked as a guess.
2. For each, find at least two sources and record each with its date.
3. Write the rate as a range: low, typical, high.
4. Replace the guess with the typical rate, keeping the range alongside it.
5. Re-run the plan (see **ci-plan-routes** ["Compare ways to reach your revenue target" on Agensi] and **ci-price-to-target** ["Work out what to charge to hit your target" on Agensi]) and show what changed.

## Give back

Each offer's old guess, the market range with sources and dates, the new price, and how the plan changed.

## With the engine

Update the prices in the business's `target.json` and remove "placeholder" from `catalogue_note` for the prices you have replaced. Market rates are private data; keep them out of public repos.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

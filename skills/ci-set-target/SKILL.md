---
name: ci-set-target
title: Set the target
description: |
  Use when a business or creator states a revenue goal and it needs turning into a clear target with hours, offers, prices and limits, before any planning or reality check.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Set the target

Turns "we want £100k" into a target sheet that every other skill can work from.

## Ask the person (in one short message)

1. The revenue number and the period it covers (for example £100,000 in 2027).
2. Roughly what they earned in the last 12 months.
3. How many hours a week they (or the team) can give to delivering and selling.
4. What they sell. For each offer: what one unit is (per month, per project, one-off, per day), the price, and the hours one unit takes to deliver.
5. Any hard limits: most clients they can take, how many units they can produce a month, stock on hand.
6. Which of those prices are real (they have charged it) and which are guesses.

## Steps

1. Restate the target per month and per period, so the person sees the size of it.
2. Build the offer table: offer, unit, price, hours per unit, real or guessed price.
3. Divide the target by last year's revenue and state the multiple (for example "about 1.7 times last year"). Do not judge it yet; that is the reality check's job.
4. List any offers the person mentions but has never sold as "untested ideas", separately from the offer table.

## Give back

A target sheet: the number, the period, hours a week, the offer table and the limits.

## With the engine

Write the sheet as the engine's `target.json`:

```json
{
  "target_gbp": 100000,
  "period": "2027",
  "hours_per_week": 10,
  "max_consulting_clients": 3,
  "catalogue_note": "Prices marked as guesses are placeholders.",
  "catalogue": {
    "consulting_retainer": {"unit": "client per month", "price_gbp": 2750, "hours_per_unit": 16},
    "template_pack": {"unit": "sale", "price_gbp": 100, "hours_per_unit": 0}
  }
}
```

Any unit containing "month" is treated as recurring monthly. Keep this file private: it is the business's data, never part of a public repo.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

---
name: ci-price-to-target
title: Price to the target
description: |
  Use when someone needs to know what to charge, or how many to sell, on each route to reach their revenue target within their hours.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Price to the target

Works backwards from the gap to the price or volume each route needs.

## Ask the person

The gap (from the reality check), the routes they want to use, the hours each unit takes, their free hours, and any market rates they know.

## Steps

1. Split the gap across the chosen routes (ask, or use the route mix).
2. For each route, work out both:
   - **Price needed** = the route's share of the gap ÷ the units they can deliver in their hours.
   - **Units needed** = the route's share of the gap ÷ today's price.
3. Compare the price needed with market rates. If no rates are known, say the comparison is missing; don't guess one.
4. Offer three ways to close each route's share: raise the price, sell more, or move the share to another route.

## Give back

Per route: today's price, price needed, units needed at today's price, hours that takes, and how the price compares with the market (or "no market data").

## Related

**ci-plug-in-market-rates** ["Replace guessed prices with real market rates" on Agensi] replaces guessed prices with real ones.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

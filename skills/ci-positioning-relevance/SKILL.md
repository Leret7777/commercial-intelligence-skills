---
name: ci-positioning-relevance
title: Positioning relevance
description: |
  Use when comparing the business's positioning with each account's, to find who is heading the same way, who is drifting apart, and where the business is heading somewhere its customers aren't.
category: Commercial intelligence: Positioning
tags: [commercial-intelligence, positioning]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Positioning relevance

Puts the business's positioning beside each account's and says how relevant they are to each other, and which way that is moving.

## Needs

The business's positioning (**ci-read-own-positioning** ["See where your business is really heading" on Agensi]) and each account's (**ci-read-account-positioning** ["Work out what a company will buy next" on Agensi]).

## Steps

1. **For each account, rate relevance:**
   - Strong: what they are heading toward is what the business sells or is moving toward.
   - Partial: some overlap.
   - None: no meaningful overlap.
2. **Mark the direction:** converging (moving closer), steady, or drifting apart (used to overlap, now less).
3. **Look across the whole basket for the business-level gap:** where many accounts are heading one way and the business's own attention is going another. Example: 50 people at deep tech companies engage with one topic, while the creator spends under a tenth of their own attention on it.
4. Put the accounts with strong relevance and high amounts at the top.

## Give back

A table of accounts (relevance, direction, amount), plus the business-level gap in one or two sentences. Then pass the findings to **ci-cost-of-acting-on-positioning** ["Weigh up acting on a market shift" on Agensi] to decide what to do.

## With the engine (version 2)

`get_relevance` returns how much the business's positioning and its audience's overlap, now, before and window by window, read from what each side does, with each subject's share on both sides and which way the audience is moving.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

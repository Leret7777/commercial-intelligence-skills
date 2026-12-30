---
name: ci-ask-why
title: Ask why
description: |
  Use whenever the accounts don't add up to the revenue target, to give each gap a reason before recommending anything.
category: Commercial intelligence: Action
tags: [commercial-intelligence, action]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Ask why

A gap sits in a specific place and exists for a reason. Find the reason before acting.

## Reasons and their actions

| Reason for the gap | Action |
| --- | --- |
| Not enough is known about an account | Go and get the information |
| An account hasn't moved in months | Find out why before pushing harder |
| Experience is falling | Fix the cause, if the fix is worth its cost |
| The signals about an account disagree | Resolve the conflict (**ci-resolve-signal-conflicts** ["Find out why customer data disagrees" on Agensi]) |
| Too few accounts in the basket | Bring more in, and say from where (**ci-surface-not-reached** ["Find new companies like your best customers" on Agensi]) |
| Positioning is drifting apart | Weigh acting on it (**ci-cost-of-acting-on-positioning** ["Weigh up acting on a market shift" on Agensi]) |
| Demand is ahead of delivery | Use the delivery options (**ci-delivery-options** ["Find ways to meet demand you can't supply yet" on Agensi]) |
| The business's own data is missing, such as factory capacity | Flag it and ask for it |

## Steps

1. Locate the gap: which stage, which group of accounts, which route.
2. Test each reason against the evidence, and keep the ones the evidence supports.
3. Pick the main reason, and give its action.

## Give back

Where the gap sits, its size, the reason with evidence, and the action. If two reasons apply, list both in order of size.

## With the engine (version 2)

`get_gaps` returns every gap with its reason (not enough known, hasn't moved, experience falling, evidence disagrees, too few in the basket, demand ahead of delivery, own data missing), what is at stake, the accounts or subjects involved and what to do.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

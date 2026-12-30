---
name: ci-build-basket
title: Build the basket
description: |
  Use when sorting every account a business touches into a stage, from not yet reached to former customer, based on behaviour rather than labels.
category: Commercial intelligence: Basket and evidence
tags: [commercial-intelligence, basket-and-evidence]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Build the basket

Puts every account the business touches into one basket, each at a stage worked out from what they actually do.

## The stages

| Stage | Rule |
| --- | --- |
| Not yet reached | Fits the business but has never interacted (for example added from a target list) |
| Audience | Has interacted: followed, subscribed, liked, commented, opened |
| Prospect | Has asked something, read pricing or docs, replied with interest, or an agent has researched on a company's behalf several times |
| Customer | A monthly payer who paid in the last 45 days, or a one-off buyer in the last 120 days, and hasn't cancelled since |
| Former customer | Paid before, isn't a customer now |

## Steps

1. Apply the stage rules to every account from its events. Ignore the business's own stage labels for this, and report each label that disagrees as stale.
2. **Former customers: pause or exit.** If they kept engaging (four or more interactions within 60 days of cancelling), it's a pause. Otherwise it's an exit.
3. **Feeling:** read what they wrote. Mostly positive, mostly negative, mixed, or unknown.
4. **Linked accounts:** see **ci-link-accounts** ["Link contacts to companies and find who decides" on Agensi].

## Give back

Counts by stage, pauses and exits, stale labels, feelings, and the list of accounts with stage, feeling and the evidence for each.

## With the engine

The engine builds the basket on every run. The stage counts are in `basket.stages`. The time windows above are its settings.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

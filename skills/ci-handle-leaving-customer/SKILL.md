---
name: ci-handle-leaving-customer
title: Handle a leaving customer
description: |
  Use when a customer cancels or says they are leaving, to tell a pause from a real exit and respond without buying them back with price.
category: Commercial intelligence: Experience
tags: [commercial-intelligence, experience]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Handle a leaving customer

## Pause or exit

- **Pause:** they stopped paying but keep engaging (still opening, commenting, using, replying). Value received is high, so they are likely to come back.
- **Exit:** engagement stopped too, often with negative feedback. Value received is low.

## Rules

1. **Never buy a customer back with price.** Discounting to save them teaches customers that threatening to leave gets a better deal. A favourable price goes to the customers who stay, to turn everyday users into power users and partners.
2. **If the cause is fixable** (a delivery failure, a billing mistake), fix it. That is cheaper than losing the account.
3. **Flag large accounts early,** before they reach this point (see **ci-rank-concentrated-risk** ["Rank at-risk customers by revenue at stake" on Agensi]).
4. **Record the reason they gave.** A leaving customer's reason is evidence (see **ci-record-outcome** ["Log sales outreach results, including no replies" on Agensi]).
5. **Move them to the former customer stage.** They stay in the basket; some come back when their situation or the offer changes.

## Steps

1. Decide pause or exit from their engagement since cancelling (see **ci-value-received** ["Check a customer is getting what they paid for" on Agensi]).
2. Find the cause: their reason, the experience facts, and any change in situation (see **ci-spot-situation-change** ["Spot when a customer's needs have changed" on Agensi]).
3. Respond. Pause: keep the value coming and expect them back. Exit with a fixable cause: fix it and tell them. Exit without one: thank them, record the reason, and leave the door open.

## Give back

Pause or exit, the cause, the response, and the reason recorded.

## With the engine

The engine marks each former customer as `pause` or `exit` (a pause is four or more interactions within 60 days of cancelling).

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

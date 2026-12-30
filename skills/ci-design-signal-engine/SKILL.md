---
name: ci-design-signal-engine
title: Design a signal engine
description: |
  Use when adding a new signal engine: an independent watcher that moves through the accounts and writes evidence about what each one could contribute to the revenue target.
category: Commercial intelligence: Signals
tags: [commercial-intelligence, signals]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Design a signal engine

A signal engine is one small, independent watcher. It reads the target, looks at one kind of behaviour across every account, and writes evidence. Engines never talk to each other; they all read the same target and write to the same basket of accounts. That is what lets engines be added, removed or swapped without anything breaking.

## Every engine answers one question

"Does this account's [behaviour] show it can contribute [amount] toward the target, and how sure are we?"

## Steps

1. **Name it** after the behaviour it watches, for example payments, engagement trend, positioning, agent research, delivery.
2. **Write its question** in the form above.
3. **List its inputs:** which events or facts it reads, and which stages it applies to.
4. **Write its rule:** what counts as a signal, over what time window, and what amount and confidence it supports.
5. **Define what it writes** for each account: the fact, the amount it supports, confidence, source and date. It never adds to another engine's amount (see **ci-evidence-rules** ["Value an account without double counting" on Agensi]).
6. **Test it** on a case where the right answer is known.

## Give back

A one-page engine definition: name, question, inputs, stages, rule, output, and the test case.

## Examples

| Engine | Watches | Writes |
| --- | --- | --- |
| Payments | Payments and cancellations | Customer or former customer; amount from what they pay |
| Engagement trend | Opens, comments, replies over time | Rising or falling attention; flags a slow slide |
| Agent research | An agent repeatedly reading docs or repos | The company it acts for is evaluating |
| Positioning | News, job posts, funding, what they say | What the account is heading toward |

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

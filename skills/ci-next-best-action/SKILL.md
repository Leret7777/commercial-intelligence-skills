---
name: ci-next-best-action
title: Compose the next best action
description: |
  Use when turning everything known about an account, or about the whole business, into the single next action, with what, why, worth, cost and evidence.
category: Commercial intelligence: Action
tags: [commercial-intelligence, action]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Compose the next best action

Every finding ends as one action, not a score to watch.

## The shape of an action

- **What is happening**
- **Why** (the cause, from **ci-ask-why** ["Find out why you're short of your revenue target" on Agensi])
- **What it is worth** against the target
- **The next step:** specific, with who and when
- **What it costs:** hours or money
- **The evidence:** facts with sources and dates
- **How sure we are**

## Steps

1. Gather the candidate actions from the other skills for this account (or for the business).
2. Drop duplicates and any action the evidence doesn't support.
3. Pick the one with the most value for its cost. Keep the next two as "then".
4. Write it in the shape above, in plain words.

## Example

Not "churn risk: high", but: "Delivery delays have taken this account's experience from 8 to 3. It is worth £40,000 this year. Fix the shipping schedule first; it takes about two hours to agree with the supplier. Evidence: three late orders since October, replies slowed from hours to days."

## With the engine (version 2)

`get_brain_context` gives your model everything the engine worked out, and `submit_actions` checks and prices its choices against the target.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

---
name: ci-slide-or-break
title: Slow slide or sudden break
description: |
  Use when an account's experience is falling, to tell a slow slide from a sudden break, because each needs a different response.
category: Commercial intelligence: Experience
tags: [commercial-intelligence, experience]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Slow slide or sudden break

## The difference

- **Slow slide:** builds up over weeks. Scores like 10 in April, 5 in August, 2 in December. Needs steady, measured action on the cause.
- **Sudden break:** arrives at once. A termination notice, a key person leaving, a confirmed budget cut, broken trust. Needs a fast, firm response.

## Steps

1. Look at the experience score over time (see **ci-score-experience** ["Score customer health without surveys" on Agensi]) and the latest messages and events.
2. **If any break event is present,** label it a sudden break, whatever the trend says.
3. **If there's no break event and the score has fallen over several periods,** label it a slow slide.
4. **Respond:**
   - Slide: name the cause, fix it if the fix is worth its cost, and check again next period.
   - Break: this week, speak to the decision maker to find the cause, and plan for the revenue leaving the target until it is saved.

## Give back

Slide or break, the evidence, the cause if known, the response, and the revenue at stake.

## With the engine (version 1.1)

The engine labels every customer `healthy`, `slow slide`, `sudden break` or `not enough data`, with the cause. A sudden break is a customer, or a contact at a customer company, saying they are leaving. A slide is an experience score at or below 6, or a customer of three months or more who pays but hasn't engaged or replied in the last three months. Use `get_experience`, optionally with a status filter.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

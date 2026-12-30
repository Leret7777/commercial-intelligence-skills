---
name: ci-score-experience
title: Score experience from facts
description: |
  Use when measuring how an account's experience is going, from facts about value received, delivery and service, and the relationship, instead of surveys.
category: Commercial intelligence: Experience
tags: [commercial-intelligence, experience]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Score experience from facts

Experience replaces churn as the thing to watch. Churn is what an account's amount falling to zero looks like after the fact; the cause always happened earlier, in the experience.

## Two kinds of experience, read separately

- **Product experience:** inside the product. Usage, the features they rely on, where they get stuck.
- **Customer experience:** everything around the product. Onboarding, delivery, billing, support.

## The facts, in three groups

1. **Value received:** see **ci-value-received** ["Check a customer is getting what they paid for" on Agensi].
2. **Delivery and service:** late orders, delivery speed, support tickets, problems fixed or left open.
3. **Relationship:** how often you're in contact, how quickly they reply, the tone of their messages, whether their team and senior sponsor stay in place, and silence. Signs of trouble: replies slowing from within the hour to days, shorter and vaguer answers, language turning formal ("per our agreement"), the sponsor fading out.

## Steps

1. Gather the facts in each group for the period.
2. Score each group from 0 to 10, and give the reason in one line.
3. Combine them into one score. Weight the groups equally until there are enough past outcomes to learn better weights (see **ci-learn-weights** ["Learn which customer signals really matter" on Agensi]).
4. Record the facts behind the score, so every drop comes with its cause.
5. Never use survey scores here; they are feeling (see **ci-feeling-vs-experience** ["Spot happy customers who might still leave" on Agensi]).

## Give back

The score, the three group scores with reasons, product versus customer experience, and the facts behind any drop.

## With the engine (version 1.1)

The engine scores every customer. Use `get_experience` on the live service, or the `experience` block in the engine's JSON result. Each customer has `experience_score`, a score per group in `groups` with the reason, `status` and `cause`. Groups with no data are left out rather than guessed. Repeat the scores as given; the weights are settings until the outcomes record can set them.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

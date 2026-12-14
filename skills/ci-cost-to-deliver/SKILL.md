---
name: ci-cost-to-deliver
title: Cost to deliver
description: |
  Use when someone needs to know what each sale, customer or route costs to win and deliver, so they don't chase revenue that loses money.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Cost to deliver

Puts a cost beside every amount, so the plan chases revenue worth having. This is not about cutting costs; it is about choosing which revenue to go after.

## Ask the person

For each offer: hours to deliver one unit, materials, shipping, tools or software, support time, what it costs to win a sale (ads, outreach time), and what an hour of their time is worth.

## Steps

1. **Per unit:** cost = hours × hourly value + materials + shipping + tools + support + cost to win. Margin = price − cost.
2. **Per hour:** margin per hour = margin ÷ hours per unit.
3. **Per account:** revenue from the account − its cost to serve (extra support, delivery problems, discounts).
4. **For the target:** add up the cost of the planned route mix. The target now has a second number: what it costs to reach.
5. Flag every route and account where cost is at or above revenue.

## Give back

A table: route, price, cost, margin, margin per hour. Then accounts that cost more than they bring, and the total cost of reaching the target.

## With the engine (version 2)

`get_account` returns the hours to win and deliver each account, and money to deliver where the catalogue gives a cost per unit.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

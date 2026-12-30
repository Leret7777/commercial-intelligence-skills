---
name: ci-evidence-rules
title: Evidence rules
description: |
  Use whenever several pieces of evidence point at the same account, to combine them into one amount and a confidence level without double counting.
category: Commercial intelligence: Basket and evidence
tags: [commercial-intelligence, basket-and-evidence]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Evidence rules

How evidence about an account is combined. Follow these whenever an account has more than one signal.

## The rules

1. **Evidence explains an amount; it never adds to it.** If usage and payments both point to £5,000, the account is worth £5,000 with two reasons, not £10,000.
2. **Agreeing evidence raises confidence, not the amount.** Use three levels: low (one piece of evidence), medium (two independent pieces that agree), high (three or more that agree).
3. **Disagreeing evidence is a flag.** If usage says £5,000 and payments say £1,000, don't average them. Flag the conflict and work out why (see **ci-resolve-signal-conflicts** ["Find out why customer data disagrees" on Agensi]).
4. **Different sales do add up.** A renewal of what they already buy and a new product they don't have yet are two separate amounts.
5. **The amount is what they could realistically contribute this year,** not what they might spend one day.
6. **Every piece of evidence carries its source and date,** so the amount can explain itself.

## Give back

For each account: the amount, the confidence level, the evidence list (fact, source, date), any conflicts, and any separate sales listed on their own lines.

## With the engine (version 2)

`get_account` returns the account's one amount per offer, each with its confidence and every piece of evidence behind it. Agreeing evidence raises confidence; disagreeing evidence is flagged; a person's push toward a purchase shows as evidence for their company.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

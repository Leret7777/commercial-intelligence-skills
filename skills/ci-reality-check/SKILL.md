---
name: ci-reality-check
title: Run the reality check
description: |
  Use when someone asks whether their revenue target is realistic, how far they are from it, or what to do to reach it, and they have sales records of any kind.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Run the reality check

Works out where the business stands against its target, finds the gap, and gives a verdict with a first plan.

## Ask the person

- Their target sheet. If they don't have one, use **ci-set-target** ["Turn a revenue goal into a clear target sheet" on Agensi] first.
- Their sales records for the last 12 months, in any format: who paid, for what, when, how much. Note any customer who has said they are leaving.

## Steps without the engine

Do the sums in code if you can, and show the working either way.

1. **Clean the records.** One row per payment. Merge the same customer appearing twice. Read amounts in any format ("£8.00", "8"). List what you fixed.
2. **Where they stand.**
   - Revenue in the last 12 months, by offer.
   - Recurring run rate: customers still paying a monthly offer (paid in the last 45 days and not cancelled since) × monthly price × 12.
   - One-off revenue in the last 12 months.
   - Expected next year = recurring run rate + one-off revenue.
   - Take out any recurring customer who has said they are leaving, and say so.
3. **The gap** = target − expected next year.
4. **Hours.** Committed hours a year = current recurring clients × hours per unit × 12. Free hours = hours a week × 52 − committed hours.
5. **Routes.** Use **ci-plan-routes** ["Compare ways to reach your revenue target" on Agensi] to build the mix that closes the gap within the free hours.
6. **Verdict.** Use **ci-judge-ambition** ["Is your revenue target too ambitious?" on Agensi].

## Give back

One message, in this order: target and verdict; what to expect from what they already have, and the gap; hours committed and free; any customer leaving; the route mix to start with; anything the evidence can't cover and the untested routes that could; how many accounts they have reached, what each is worth now and what the target needs each to be worth.

## With the engine

```
python3 -m ci_engine --data <data folder> --source <mapping file> --json
```

Add `--as-of YYYY-MM-DD` when the data is old or a sample. Then use **ci-read-result** ["Explain a revenue check in plain words" on Agensi]. Do not redo the engine's sums.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

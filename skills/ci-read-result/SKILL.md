---
name: ci-read-result
title: Read the result
description: |
  Use when explaining a commercial intelligence result, from the engine or a reality check, to a person in plain words and turning it into actions.
category: Commercial intelligence: Target and standing
tags: [commercial-intelligence, target-and-standing]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Read the result

Turns a result into a short, plain explanation and a list of actions, without changing any number.

## Steps

1. **Check the data first.** If the cleaning report shows a big problem (many unreadable amounts, many merged duplicates, a source that sent nothing), say so before the verdict.
2. **Lead with the verdict and the single most important action.**
3. **Then the why:** what they can expect, the gap, any customer leaving, and the hours.
4. **Then the plan:** the route mix, and the untested routes worth a small test.
5. **Then the caveats:** guessed prices, the growth limit, anything estimated.

## Reading the engine's JSON

| Key | What it means |
| --- | --- |
| `verdict` | Too ambitious, realistic, or not ambitious enough |
| `standing.expected_next_year` | Recurring run rate plus last year's one-off revenue |
| `standing.recurring_leaving` | Recurring customers who have said they are leaving; left out of the expected revenue |
| `plan.gap` | Target minus expected |
| `plan.free_hours_per_year` | Hours left after current clients |
| `plan.mix` | Tested routes to grow, with units, pounds and hours |
| `plan.left_after_mix` | What the evidence can't cover |
| `plan.untested_that_could_fill` | Routes with no evidence yet that could fill the rest |
| `basket.stages` | How many accounts sit at each stage |
| `data_cleaning` | What the engine had to fix in the data |
| `assumptions` | The settings behind the result |

## Rules

Use the numbers exactly as given (rounding to the nearest pound is fine). Never recalculate them or add figures of your own.

## Give back

Five lines or fewer for the summary, then the actions as a short list.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

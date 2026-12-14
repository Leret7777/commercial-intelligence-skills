---
name: ci-resolve-signal-conflicts
title: Resolve signal conflicts
description: |
  Use when two or more signals about the same account disagree, for example payments say engaged but behaviour says nothing, to find out why instead of averaging.
category: Commercial intelligence: Signals
tags: [commercial-intelligence, signals]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Resolve signal conflicts

When evidence disagrees, the disagreement is itself a finding. Never average conflicting signals.

## Steps

1. **List the conflicting signals** with their sources and dates.
2. **Rule out data problems first:** the same person counted twice, an out-of-date label, late data, a missing source.
3. **Check they are about the same thing:** the same account (a person or their company?), and the same sale (a renewal and a new product are different sales).
4. **Check timing:** is one signal old and the other recent? Recent behaviour usually wins.
5. **If the conflict is real, name the likely reasons** and the question that would settle it.

## Example

A company pays for sponsorships, but nobody there opens, clicks or replies. Payments say engaged; behaviour says nothing. Likely reason: the person who signed up for it has moved on, or nobody is measuring the result. Action: ask what result they want from the sponsorship before the next renewal.

## Give back

The conflict, what was ruled out, the most likely reason, and the question or action that settles it.

## With the engine (version 2)

`get_accounts` with `flag` set to `evidence disagrees` returns every account where the evidence conflicts, with what each source says.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

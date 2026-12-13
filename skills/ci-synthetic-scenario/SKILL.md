---
name: ci-synthetic-scenario
title: Create a synthetic scenario
description: |
  Use when a new situation needs testing in the commercial intelligence engine: add it to the synthetic data as a planted case with a known right answer.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Create a synthetic scenario

The engine is tested on made-up data with planted cases. Each planted case is a situation with a known right answer that the engine never sees.

## Steps

1. Describe the situation in one sentence, for example "a customer cancels three times but engages every week".
2. In `synthetic/generate.py`, add a block that creates the accounts and events for it. Make it as messy as real data would be.
3. Call `case(...)` with the expected stage, flag, cause, action and what the account is primed for. These go to the `truth/` folder, which the engine never reads.
4. Regenerate the data with `python3 generate.py` in the `synthetic/` folder.
5. Add a check for the case in `verify.py`, and run it.
6. Update the planted-cases table in `synthetic/README.md`.

## Give back

The new case, its expected answer, and the check result.

Engine repo: https://github.com/Leret7777/commercial-intelligence-engine

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

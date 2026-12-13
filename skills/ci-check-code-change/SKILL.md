---
name: ci-check-code-change
title: Check a code change
description: |
  Use before accepting any change to the commercial intelligence engine's code, to make sure nothing that used to work has broken.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Check a code change

## Steps

1. Run `python3 verify.py` in the engine repo. Every check must pass.
2. If the change fixes a bug, first add a planted case that reproduces the bug (see **ci-synthetic-scenario**), confirm it fails before the fix and passes after.
3. Run the engine on the synthetic data and compare its message with the README's example. If the numbers changed, the change must explain why, and the README is updated.
4. Change code or weights, never both in one change.
5. Give the change a version label and a one-line note of what changed.

## Give back

The check results, any new planted case, and the version note.

Engine repo: https://github.com/Leret7777/commercial-intelligence-engine

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

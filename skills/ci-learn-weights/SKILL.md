---
name: ci-learn-weights
title: Learn the weights
description: |
  Use once enough outcomes are recorded, to learn how much each signal really counts (for example how often slowing replies came before a customer left) and update the weights safely.
category: Commercial intelligence: Learning
tags: [commercial-intelligence, learning]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Learn the weights

Weights say how much each signal counts. They are learned from what actually happened, not set by opinion. This is ordinary counting and statistics, not a language model.

## Steps

1. **Start with every signal at equal weight.**
2. **Count outcomes:** for each signal, how many accounts showed it, and of those how many later left, renewed, grew or bought. Example: "replies slowed for six weeks: 40 accounts showed it, 28 left."
3. **Turn counts into weights:** a signal that came before an outcome much more often than average gets more weight.
4. **Test before switching:** run the new weights and the old ones on past data. Switch only if the new ones predict outcomes better.
5. **Version everything:** save each weights file with a number, and keep the old ones so you can switch back.
6. **Change one thing at a time:** new weights with the old method, or a new method with the old weights. Never both at once.

The weights never settle on a fixed number; they keep shifting as new outcomes come in. With only a handful of outcomes, say the weights are rough.

## Give back

The new weights beside the old ones, how many outcomes they rest on, the test result, and whether to switch.

## With the engine (version 2)

`get_learning` returns the learned weights: for each kind of action, the chance it works, how often it is followed and how results compared with what was expected, each change kept as a version. Outreach starts from the business's own record.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

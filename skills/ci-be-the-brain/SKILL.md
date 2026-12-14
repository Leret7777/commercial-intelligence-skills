---
name: ci-be-the-brain
title: Be the engine's brain
description: |
  Use when your own model should decide the commercial intelligence engine's actions: read what the engine worked out, choose what to do next against the revenue target, hand the choices back to be checked and priced, and record what happened.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, connect to a running commercial intelligence engine first (its MCP server): https://github.com/Leret7777/commercial-intelligence-engine

# Be the engine's brain

The engine is built so a model is the brain and the code is everything around it. The code reads every account and every action and works out where the business stands. You, the model, decide what to do. The code then checks each choice, prices it and records it, so later runs can learn whether it worked.

## Steps

1. Call `get_brain_context`. It returns the brain's standing instructions and everything the code worked out: the target and gap, the routes, every gap with its reason, the accounts grouped by what they are primed for, positioning and relevance between the business and its audience, the actions you may choose, what has been learned so far, and recommendations still open.
2. Follow the instructions it returns. Start from the gap. Choose at most eight actions, each from the allowed list, each with a plain reason and the evidence ids it rests on. Stay within the hours free.
3. Call `submit_actions` with your choices. The code turns down anything that isn't allowed, cites evidence that doesn't exist or doesn't fit the hours, and says why. It prices the rest in money a year against the gap and in hours, and records them.
4. Give the person the message `submit_actions` returns. Repeat its numbers as given.
5. When something happens that the data can't show (a call, a meeting, a no), call `record_outcome` with the recommendation's id. A no is evidence: it teaches the engine as much as a yes.
6. To see what has been learned, call `get_learning`.

## Give back

The actions the code accepted, each with what it is worth, its hours and why; anything it turned down and the reason; and what to record once results come in.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

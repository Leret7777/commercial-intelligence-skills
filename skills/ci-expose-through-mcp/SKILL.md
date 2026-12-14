---
name: ci-expose-through-mcp
title: Expose the engine through MCP
description: |
  Use when running the commercial intelligence engine as an MCP server agents can call, connecting an agent to it, or adding a new action to it.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Expose the engine through MCP

An MCP server is a small program that gives AI assistants a set of tools they can call. It is how the engine serves machines. The engine repo includes one: `ci_engine/server.py`.

## The actions it offers

Every call needs the access key, sent as `Authorization: Bearer <key>`. Only `submit_actions` and `record_outcome` write, and only to the learning record; nothing changes the business's data.

| Action | What it returns |
| --- | --- |
| `get_brain_context` | For your own model to be the brain: the instructions and everything the code worked out (see the skill ci-be-the-brain) |
| `submit_actions` | Your model's choices, checked, priced against the target and recorded; anything turned down, with the reason |
| `record_outcome` | Records what happened to a recommendation, where the data can't show it |
| `get_learning` | The learned weights, recent results, open recommendations, relevance run by run |
| `run_reality_check` | The full result and a plain message: verdict, gap, route mix, leaving customers, basket by stage |
| `judge_ambition` | The verdict with the numbers behind it, and the assumptions |
| `plan_routes` | Every route, the mix from tested routes, what is left, untested routes that could fill it |
| `get_gaps` | Every gap with its reason, what is at stake and what to do |
| `get_accounts` | Accounts with their amount, confidence, primed-for labels, positioning and cost; filter by label or flag |
| `get_account` | One account in full: evidence, positioning, experience, flags, any "no" on record |
| `get_relevance` | The business's and its audience's positioning, and the relevance between them over time |
| `get_experience` | Experience in place of churn: score, slow slide or sudden break, cause, revenue at risk |
| `get_basket` | Accounts, optionally one stage, largest payers first |
| `data_quality` | What the engine had to fix in the data, and out-of-date stage labels |
| `get_usage` | For the owner: calls per tool, per day and per key, never what was asked |

## Run it

- **On your own computer:** `pip install -r requirements.txt`, then `CI_DATA=<data folder> CI_SOURCE=<mapping file> CI_API_KEY=<a key> python3 -m ci_engine.server`. It listens at `http://localhost:8080/mcp`.
- **On Google Cloud:** `bash deploy/deploy_service.sh` in Cloud Shell. It prints the address (ending in `/mcp`) and the access key.
- **Check it:** `python3 tests/check_server.py`.

## Adding an action

1. Add a function to `ci_engine/server.py` with the `@server.tool` decorator. It must call the engine's code; the server never works out numbers itself.
2. Make the answer carry its evidence, so an agent can explain it to a person.
3. Keep it read-only unless it only writes to the learning record. Anything that would change the business's data needs a person's approval.
4. Add a check for it in `tests/check_server.py`, and run `verify.py`.
5. Update the skills that should now call it for their numbers.

## Give back

The address, how agents connect, and a test call with its answer.

Engine repo: https://github.com/Leret7777/commercial-intelligence-engine

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

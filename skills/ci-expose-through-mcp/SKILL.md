---
name: ci-expose-through-mcp
title: Expose the engine through MCP
description: |
  Use when making the commercial intelligence engine available to AI agents through an MCP server, so agents can ask it questions instead of reading files.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Expose the engine through MCP

An MCP server is a small program that gives AI assistants a set of tools they can call. It is how the engine serves machines. The engine repo doesn't include one yet; this skill is the plan for building and running it.

## The tools to offer

| Tool | What it returns |
| --- | --- |
| `run_reality_check` | The full result for a data folder and target |
| `get_basket` | Accounts at a given stage, with evidence |
| `get_account` | One account: stage, amount, confidence, experience, evidence |
| `get_actions` | The next best actions, highest value first |

## Steps

1. Build the server so each tool calls the engine's code. Calculations stay in the engine; the server never works out numbers itself.
2. Make every answer carry its evidence and sources, so an agent can explain it to a person.
3. Make the tools read-only by default. Anything that changes data needs a person's approval.
4. Run it on Google Cloud (Cloud Run) behind an access key. It only runs when called.
5. Update the other skills so that, where the MCP server is available, agents call it for the numbers.

## Give back

The tool list, where it runs, how agents connect, and a test call with its answer.

Engine repo: https://github.com/Leret7777/commercial-intelligence-engine

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

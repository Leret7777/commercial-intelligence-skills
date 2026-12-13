---
name: ci-signals-out
title: Signals out
description: |
  Use when turning findings into messages or data that people, organisations and machines can act on, and deciding what is an alert and what waits for a weekly summary.
category: Commercial intelligence: Signals
tags: [commercial-intelligence, signals]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Signals out

There is no interface. Each finding goes out as a signal to a place the reader already uses.

## Every signal carries

What is happening; why; what it is worth against the target; the next step; the evidence and its sources; the date; and how sure we are.

## Timing

- **Alert now:** a sudden break, such as a termination notice, a key person leaving or a large account cancelling.
- **Weekly summary:** slow slides, routine actions, progress against the target.

Sending everything as an alert teaches people to ignore every message.

## Where it goes

| Reader | Where | Form |
| --- | --- | --- |
| People | Email, WhatsApp or SMS | A short message, one action first |
| Organisations | The CRM as a task with an owner, a Teams or Slack channel, a Jira ticket | The action, attached to the account |
| Machines | An MCP server agents can ask, or a webhook that pushes when something changes | Structured data |

## Example signal for machines

```json
{
  "signal": "client_leaving",
  "message": "Ferro Dynamics has given notice to end its retainer",
  "worth_gbp": 33000,
  "next_step": "Call the sponsor this week to find the cause",
  "evidence": ["email 2026-11-20: notice to end the retainer"],
  "confidence": "high",
  "as_of": "2026-12-08"
}
```

## With the engine

`--send email` delivers the message with the full result attached as JSON; `--json` prints it for other systems.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

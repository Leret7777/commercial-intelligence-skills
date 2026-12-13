---
name: ci-connect-source
title: Connect a source
description: |
  Use when a new data source (a CRM, payments, a platform export, a spreadsheet) needs connecting so its records can be read as accounts and events.
category: Commercial intelligence: Data in
tags: [commercial-intelligence, data-in]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Connect a source

Translates one platform's way of storing data into the standard shape the other skills and the engine read.

## The standard shape

- **Accounts:** id, type (person, company, agent, or self for the business itself), name, email, the company a person works for or an agent acts for, industry, size, funding stage, hiring, the business's own label for their stage, when first seen, and how they were added (interaction, target list, relationship).
- **Events:** which account, when it happened, when it arrived, the source, what kind of event, an amount, any text, and reply time.
- **Event kinds:** payment, cancel, attention (follow, subscribe), engage (like, comment, open, star), conversation (an email or message from them), research (reading pricing pages, docs, repos), other.

## Ask the person

A small sample of the export (a few rows with the header row) and what the platform is.

## Steps without the engine

1. Match each column to the standard shape. Say which columns have no match and which standard fields are missing.
2. Match the platform's event names to the event kinds.
3. Return two tidy tables, accounts and events, and a list of what you couldn't map.

## With the engine

Write a mapping file like `sources/synthetic_csv.json` in the engine repo: for accounts, events, and optionally record and relationships, give the file name, a `columns` section linking standard names to the platform's column names, and a `types` section linking the platform's event names to event kinds. Then run the engine and read `data_cleaning`. Any name under `unknown_event_types` needs adding to `types`. Run again until it is empty.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

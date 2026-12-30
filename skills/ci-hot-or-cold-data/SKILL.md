---
name: ci-hot-or-cold-data
title: Hot or cold data
description: |
  Use when deciding how much cleaning a data source needs: raw data straight from a platform (hot) or cleaned data from a warehouse (cold).
category: Commercial intelligence: Data in
tags: [commercial-intelligence, data-in]
---

**Needs the engine:** No. Works in any Claude with the person's own information.

# Hot or cold data

Decides what a source needs before it can be trusted.

## The two kinds

- **Hot:** straight from a platform or its API. Not cleaned. Formats change without warning, duplicates appear, times can be missing or late.
- **Cold:** from a data warehouse. Already cleaned and checked, usually slower to arrive.

## Ask the person

Where the data comes from, how they get it (export, API, warehouse table), how often it updates, and who maintains it.

## Steps

1. Classify the source as hot or cold.
2. **For hot data, check for:** mixed amount formats, missing times, events arriving days late, the same person twice, platform event names that need mapping, columns that have changed recently.
3. **For cold data, check:** how fresh it is, what cleaning was already done, whether any rows were filtered out that matter (for example cancelled customers removed).
4. Recommend: the cleaning it needs, how often to refresh it, and whether it needs a converter (see **ci-connect-source** ["Turn a CRM or payments export into clean tables" on Agensi]).

## Give back

Hot or cold, the problems found or likely, and a cleaning and refresh plan.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

---
name: ci-data-quality-triage
title: Triage data quality
description: |
  Use when a dataset needs checking before it drives any decision: duplicates, out-of-date labels, missing fields, mixed formats, late or missing times.
category: Commercial intelligence: Data in
tags: [commercial-intelligence, data-in]
---

**Needs the engine:** No, but it is better with it. Without it, work the numbers out yourself, show the working and label them as estimates. With the open-source engine (https://github.com/Leret7777/commercial-intelligence-engine) set up, the numbers come from it and are exact.

# Triage data quality

Finds what is wrong with the data, fixes what is safe to fix, and flags what needs a person.

## Check for

| Problem | How to spot it | Safe to fix? |
| --- | --- | --- |
| Same person twice | Same name and the same email before the @, ignoring case | Yes, merge into the earliest account |
| Out-of-date stage label | The label says customer but they cancelled, or similar | Yes, use behaviour, and report the label as stale |
| Mixed amount formats | "£8.00", "8", "8.00", blanks | Yes for readable amounts; flag blanks |
| Missing times | Blank event time | Use the arrival time and mark it estimated |
| Late data | Arrived a day or more after it happened | Keep it, count it |
| Future-dated events | After today | Leave them out and count them |
| Unknown event names | Not in the mapping | Flag for **ci-connect-source** ["Turn a CRM or payments export into clean tables" on Agensi] |
| Missing company details | No industry, size or funding | Flag; see **ci-add-data-provider** ["Add company data to your accounts" on Agensi] |

## Give back

A count for each problem, what you fixed, and a short list of what the person needs to decide. If more than about a tenth of payments are unreadable, say the results can't be trusted until that's fixed.

## With the engine

The engine does this automatically and reports it in `data_cleaning` (`duplicates_merged`, `amounts_unreadable`, `times_missing`, `times_estimated_from_arrival`, `arrived_late`, `out_of_order_rows`, `unknown_event_types`, `future_dated_ignored`), and stale labels in `basket.stale_crm_labels`.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

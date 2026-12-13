---
name: ci-keep-converters-working
title: Keep converters working
description: |
  Use when running the commercial intelligence engine on a schedule, to catch a data source that has broken or changed before it skews the results.
category: Commercial intelligence: Data in
tags: [commercial-intelligence, data-in]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Keep converters working

Platforms change their exports without warning. When that happens a converter breaks and the engine quietly stops getting data. This skill catches it.

## Steps

1. Compare the latest run's `data_cleaning` block with the previous runs saved in the runs folder.
2. **Raise an alert when:**
   - a source that usually sends rows sends none;
   - new names appear under `unknown_event_types`;
   - any cleaning count jumps well above its usual level (for example unreadable amounts doubling);
   - the number of accounts or events drops sharply.
3. Find the cause: look at a sample of the new export and compare its columns and event names with the mapping file.
4. Fix the mapping file (see **ci-connect-source**) and run again.
5. Turn the break into a test: add a planted case to the synthetic data that reproduces it (see **ci-synthetic-scenario**), so `verify.py` catches it next time.

## Give back

Which source broke, what changed, the fix, and the new test.

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

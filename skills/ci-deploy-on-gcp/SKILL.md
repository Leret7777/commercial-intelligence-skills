---
name: ci-deploy-on-gcp
title: Deploy and update on Google Cloud
description: |
  Use when putting the commercial intelligence engine on Google Cloud as a scheduled job that reads data from a private bucket and emails the result, or when updating that deployment.
category: Commercial intelligence: Running and building the engine
tags: [commercial-intelligence, running-and-building]
---

**Needs the engine:** Yes. To use this skill, set up the open-source commercial intelligence engine first: https://github.com/Leret7777/commercial-intelligence-engine

# Deploy and update on Google Cloud

## First time

1. Open Cloud Shell at shell.cloud.google.com.
2. `gcloud config set project YOUR_PROJECT_ID`
3. `git clone https://github.com/Leret7777/commercial-intelligence-engine && cd commercial-intelligence-engine`
4. `bash deploy/deploy.sh`, then answer: where to send results, which Gmail address to send from, and its app password (a separate password Google generates; it needs 2-Step Verification). Never use the normal password.

It creates a private bucket, keeps the password in Secret Manager, deploys the job, schedules it for Mondays at 07:00, and runs it once.

## Using real data

1. Write a mapping file for the source (see **ci-connect-source**).
2. Upload the files and the private `target.json` to the bucket.
3. In `deploy/deploy.sh`, point `CI_SOURCE` at the mapping file and remove `CI_AS_OF`, then run the script again.

## Updating

Run `bash deploy/deploy.sh` again after any code change. To pause the weekly runs: `gcloud scheduler jobs pause ci-engine-weekly --location europe-west2`.

## Give back

What was deployed, where results go, and the first email received (or the error, word for word).

## Ground rules

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

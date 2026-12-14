# Commercial Intelligence Skills

Agent skills for the commercial side of go-to-market — pipeline, trading,
variance, pricing and base management — and for running a business from its
revenue target with the commercial intelligence engine.

## What this is

A growing library of `SKILL.md` files that any agent capable of reading
skills can use. Each skill is a single self-contained file. Nothing here assumes
a particular vendor or tool.

There are two sets:

1. **Commercial intelligence engine skills (50).** They start from the revenue
   target and work back: where the business stands, how its customers and the
   business itself are positioning, what that means for the number, and the next
   action. Built on the open-source commercial intelligence engine: https://github.com/Leret7777/commercial-intelligence-engine
2. **Commercial analyst skills (2).** Trading packs and variance reviews for teams
   that work from weekly exports.

## Do I need the engine?

- **43 of the engine skills work without it.** Add the skill, give your agent your
  own information (a spreadsheet, a target, a website), and it follows the method.
  28 of these are better with the engine: without it the numbers are estimates,
  with it they are exact.
- **7 need the engine**, because they are about running or building it. Each says so
  at the top and links to the engine repo.
- The commercial analyst skills don't use the engine.

## Why it exists

Most go-to-market skills assume a stack — a CRM, an enrichment vendor, a
sequencer, a webhook firing on a signal. Large commercial teams don't work that
way. They get a weekly export from a data team, open it, and have to turn it
into a decision before the trading call.

These skills are written for that reality. Each one accepts its inputs however
the user has them — typed figures, pasted text, an uploaded file, or a live
connection to the source — and names no tool, because the reader's stack is
unknown.

## Who it's for

Commercial trading, planning and performance, CVM, pricing operations, sales
operations and commercial finance. The analyst seat: the person who receives
the data rather than the person who creates it. The engine skills are also for
founders, business owners and creators who want to know what it will take to
hit their number.

## Using a skill

Each skill is a plain markdown file. Open the one you want from the tables below
and copy its folder into your agent's skills directory — for Claude Code, your
project's `.claude/skills/` folder. To make one zip per skill for adding to
Claude, run `python3 scripts/package.py` and use the files in `dist/`. No
installation, account or tool is required.

Engine skills refer to each other by name (for example `ci-reality-check`). Add
the ones a skill mentions for the best results.

## Commercial intelligence engine skills

Every engine skill follows the same ground rules:

- Start from the revenue target. Judge every finding by what it means for that number.
- Never invent a number. Use the person's figures or the engine's. Label anything you estimate, and show how you got it.
- Use plain words. Explain any term the person may not know.
- End with an action: what to do, why, what it is worth against the target, and the evidence behind it.

| Skill | When to use it | Needs the engine? |
|---|---|---|
| **1. Target and standing** | | |
| [`ci-set-target`](skills/ci-set-target/SKILL.md) | Use when a business or creator states a revenue goal and it needs turning into a clear target with hours, offers, prices and limits, before any planning or reality check. | No |
| [`ci-reality-check`](skills/ci-reality-check/SKILL.md) | Use when someone asks whether their revenue target is realistic, how far they are from it, or what to do to reach it, and they have sales records of any kind. | No, better with it |
| [`ci-judge-ambition`](skills/ci-judge-ambition/SKILL.md) | Use when deciding whether a revenue target is too ambitious, realistic or not ambitious enough, and what would have to be true to hit it. | No, better with it |
| [`ci-plan-routes`](skills/ci-plan-routes/SKILL.md) | Use when comparing the ways to reach a revenue target: sales-led, product-led, brand and content, reshaping the offer, or a creator's mix of income routes. | No, better with it |
| [`ci-price-to-target`](skills/ci-price-to-target/SKILL.md) | Use when someone needs to know what to charge, or how many to sell, on each route to reach their revenue target within their hours. | No |
| [`ci-cost-to-deliver`](skills/ci-cost-to-deliver/SKILL.md) | Use when someone needs to know what each sale, customer or route costs to win and deliver, so they don't chase revenue that loses money. | No, better with it |
| [`ci-read-result`](skills/ci-read-result/SKILL.md) | Use when explaining a commercial intelligence result, from the engine or a reality check, to a person in plain words and turning it into actions. | No, better with it |
| **2. Data in** | | |
| [`ci-connect-source`](skills/ci-connect-source/SKILL.md) | Use when a new data source (a CRM, payments, a platform export, a spreadsheet) needs connecting so its records can be read as accounts and events. | No, better with it |
| [`ci-hot-or-cold-data`](skills/ci-hot-or-cold-data/SKILL.md) | Use when deciding how much cleaning a data source needs: raw data straight from a platform (hot) or cleaned data from a warehouse (cold). | No |
| [`ci-data-quality-triage`](skills/ci-data-quality-triage/SKILL.md) | Use when a dataset needs checking before it drives any decision: duplicates, out-of-date labels, missing fields, mixed formats, late or missing times. | No, better with it |
| [`ci-add-data-provider`](skills/ci-add-data-provider/SKILL.md) | Use when outside data about companies (funding, hiring, size, filings, news) would fill gaps in what the business knows about its accounts. | No |
| [`ci-keep-converters-working`](skills/ci-keep-converters-working/SKILL.md) | Use when running the commercial intelligence engine on a schedule, to catch a data source that has broken or changed before it skews the results. | Yes |
| **3. Basket and evidence** | | |
| [`ci-build-basket`](skills/ci-build-basket/SKILL.md) | Use when sorting every account a business touches into a stage, from not yet reached to former customer, based on behaviour rather than labels. | No, better with it |
| [`ci-link-accounts`](skills/ci-link-accounts/SKILL.md) | Use when accounts are connected: a person who works at a company, an agent acting for one, and when telling who decides a purchase from who influences it. | No, better with it |
| [`ci-evidence-rules`](skills/ci-evidence-rules/SKILL.md) | Use whenever several pieces of evidence point at the same account, to combine them into one amount and a confidence level without double counting. | No, better with it |
| [`ci-value-received`](skills/ci-value-received/SKILL.md) | Use when judging whether a customer is getting what they bought the product for, from what they do and what they say, for any kind of product or service. | No |
| [`ci-feeling-vs-experience`](skills/ci-feeling-vs-experience/SKILL.md) | Use when survey scores, reviews or a friendly contact suggest an account is happy, to check that against what is actually happening before treating it as safe. | No |
| [`ci-surface-not-reached`](skills/ci-surface-not-reached/SKILL.md) | Use when looking for accounts that fit the business but have never interacted with it, and planning how to bring them into the audience. | No, better with it |
| **4. Signals** | | |
| [`ci-design-signal-engine`](skills/ci-design-signal-engine/SKILL.md) | Use when adding a new signal engine: an independent watcher that moves through the accounts and writes evidence about what each one could contribute to the revenue target. | No |
| [`ci-resolve-signal-conflicts`](skills/ci-resolve-signal-conflicts/SKILL.md) | Use when two or more signals about the same account disagree, for example payments say engaged but behaviour says nothing, to find out why instead of averaging. | No, better with it |
| [`ci-signals-out`](skills/ci-signals-out/SKILL.md) | Use when turning findings into messages or data that people, organisations and machines can act on, and deciding what is an alert and what waits for a weekly summary. | No, better with it |
| **5. Positioning** | | |
| [`ci-read-account-positioning`](skills/ci-read-account-positioning/SKILL.md) | Use when working out what a customer, prospect or target company is trying to achieve and where it is heading, from public information and what it says. | No, better with it |
| [`ci-read-own-positioning`](skills/ci-read-own-positioning/SKILL.md) | Use when a business or creator needs to read its own positioning from its own behaviour, what it invests in, hires for, publishes and pays attention to, rather than what it says it does. | No, better with it |
| [`ci-positioning-relevance`](skills/ci-positioning-relevance/SKILL.md) | Use when comparing the business's positioning with each account's, to find who is heading the same way, who is drifting apart, and where the business is heading somewhere its customers aren't. | No, better with it |
| [`ci-cost-of-acting-on-positioning`](skills/ci-cost-of-acting-on-positioning/SKILL.md) | Use after positioning relevance, to decide whether to act on each finding: what acting would cost, what it is worth against the revenue target, and what not acting would cost. | No |
| [`ci-spot-situation-change`](skills/ci-spot-situation-change/SKILL.md) | Use when an account's circumstances may have changed (funding, a move, a new market, a new team, a launch), so the business can offer what fits the new situation before a competitor does. | No |
| [`ci-unserved-positioning-to-build`](skills/ci-unserved-positioning-to-build/SKILL.md) | Use when customers or prospects keep heading toward something the business doesn't offer, to turn that pattern into a recommendation for what to build, partner on or offer next. | No, better with it |
| **6. Experience** | | |
| [`ci-score-experience`](skills/ci-score-experience/SKILL.md) | Use when measuring how an account's experience is going, from facts about value received, delivery and service, and the relationship, instead of surveys. | No, better with it |
| [`ci-slide-or-break`](skills/ci-slide-or-break/SKILL.md) | Use when an account's experience is falling, to tell a slow slide from a sudden break, because each needs a different response. | No, better with it |
| [`ci-price-experience`](skills/ci-price-experience/SKILL.md) | Use when putting a money value on an account's experience: the revenue already earned, what it would likely bring at its old experience level, and what lifting it back is worth against the target. | No |
| [`ci-rank-concentrated-risk`](skills/ci-rank-concentrated-risk/SKILL.md) | Use when deciding which at-risk accounts matter most, by ranking them on how much revenue their falling experience puts at risk against the target instead of averaging across all accounts. | No, better with it |
| [`ci-handle-leaving-customer`](skills/ci-handle-leaving-customer/SKILL.md) | Use when a customer cancels or says they are leaving, to tell a pause from a real exit and respond without buying them back with price. | No, better with it |
| **7. Action** | | |
| [`ci-ask-why`](skills/ci-ask-why/SKILL.md) | Use whenever the accounts don't add up to the revenue target, to give each gap a reason before recommending anything. | No, better with it |
| [`ci-primed-for`](skills/ci-primed-for/SKILL.md) | Use when deciding what each account is ready for (acquire, upsell, cross-sell, renew, warm introduction, at risk or not now), based on behaviour and experience. | No, better with it |
| [`ci-find-warm-introduction`](skills/ci-find-warm-introduction/SKILL.md) | Use when trying to reach an account the business hasn't reached yet, to find a route through people the business already knows well. | No, better with it |
| [`ci-next-best-action`](skills/ci-next-best-action/SKILL.md) | Use when turning everything known about an account, or about the whole business, into the single next action, with what, why, worth, cost and evidence. | No, better with it |
| **8. Delivery** | | |
| [`ci-check-delivery`](skills/ci-check-delivery/SKILL.md) | Use when checking whether a business can actually deliver what its sales plan promises: demand against stock, production, work in progress, or the hours available. | No |
| [`ci-delivery-options`](skills/ci-delivery-options/SKILL.md) | Use when demand is running ahead of what a business can make or deliver, to find ways through across product, inventory, delivery and operations before building more capacity. | No |
| **9. Learning** | | |
| [`ci-record-outcome`](skills/ci-record-outcome/SKILL.md) | Use after every commercial action (outreach, an offer, a follow-up) to log what was done and what happened, including no reply, so later decisions learn from it. | No, better with it |
| [`ci-learn-weights`](skills/ci-learn-weights/SKILL.md) | Use once enough outcomes are recorded, to learn how much each signal really counts (for example how often slowing replies came before a customer left) and update the weights safely. | No, better with it |
| [`ci-pool-learnings`](skills/ci-pool-learnings/SKILL.md) | Use when running the hosted commercial intelligence engine for several clients, to combine what is learned across them into anonymous weights and benchmarks without holding anyone's raw data. | Yes |
| [`ci-plug-in-market-rates`](skills/ci-plug-in-market-rates/SKILL.md) | Use when prices in a plan are guesses, to replace them with real market rates for each offer or route and see how the plan changes. | No |
| **10. Running and building the engine** | | |
| [`ci-check-code-change`](skills/ci-check-code-change/SKILL.md) | Use before accepting any change to the commercial intelligence engine's code, to make sure nothing that used to work has broken. | Yes |
| [`ci-synthetic-scenario`](skills/ci-synthetic-scenario/SKILL.md) | Use when a new situation needs testing in the commercial intelligence engine: add it to the synthetic data as a planted case with a known right answer. | Yes |
| [`ci-deploy-on-gcp`](skills/ci-deploy-on-gcp/SKILL.md) | Use when putting the commercial intelligence engine on Google Cloud as a scheduled job that reads data from a private bucket and emails the result, or when updating that deployment. | Yes |
| [`ci-expose-through-mcp`](skills/ci-expose-through-mcp/SKILL.md) | Use when running the commercial intelligence engine as an MCP server agents can call, connecting an agent to it, or adding a new action to it. | Yes |
| [`ci-be-the-brain`](skills/ci-be-the-brain/SKILL.md) | Use when your own model should decide the commercial intelligence engine's actions: read what the engine worked out, choose what to do next against the revenue target, hand the choices back to be checked and priced, and record what happened. | Yes |
| **11. Selling the engine** | | |
| [`ci-demo-or-link`](skills/ci-demo-or-link/SKILL.md) | Use when deciding, from how people engage with your content, who should get a personal demo of the commercial intelligence engine and who should just get the free GitHub link. | No |
| [`ci-two-path-offer`](skills/ci-two-path-offer/SKILL.md) | Use in a sales conversation about the commercial intelligence engine, to offer two paths instead of fixed tiers: done for you at a named price, or do it yourself. | No |
| [`ci-design-partner-check`](skills/ci-design-partner-check/SKILL.md) | Use when offering a business owner a free reality check on their real numbers, in exchange for feedback, a case study and introductions, to test the engine and win a first client. | No, better with it |

## Commercial analyst skills

| Skill | What it does |
|---|---|
| [`weekly-pipeline-trading-pack`](skills/weekly-pipeline-trading-pack/SKILL.md) | Turns a weekly pipeline export plus orders and target figures into an editable KPI-and-commentary trading pack: did the week trade green, what moved, and when the pipeline lands as orders. |
| [`revenue-variance-review`](skills/revenue-variance-review/SKILL.md) | Locates a billed revenue gap against forecast, attributes it to slippage, late billing, work in progress, thin cover or seasonality, checks margin alongside it, and states what is left to cover. |

## Layout

```
skills/
└── <skill-name>/
    └── SKILL.md        (references/ alongside it, if a skill needs deeper material)
scripts/
└── package.py          (one zip per skill, into dist/)
```

## What is public and what is private

The skills are public. A business's target, prices, customer data, contacts,
market rates and learned weights are private: they never go into a skill or a
public repo.

## Author

**Leret Mutkut** — commercial data and analytics in enterprise telecoms, across
planning, performance, trading, CVM and pricing operations. Previously a product
manager and product trader on a large ITS and cloud portfolio, so these skills
are written from both sides of the number: the person producing the commercial
view and the people arguing about it on the trading call. They're written for
teams that work from BI snapshots and spreadsheets rather than a live sales
stack — the analysts who receive a weekly export and have to turn it into a
decision by Thursday.

## Licence

MIT. These skills encode method, not any employer's commercial data — no
thresholds, margin floors or internal figures appear in them.

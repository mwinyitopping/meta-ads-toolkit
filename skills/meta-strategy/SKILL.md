---
name: meta-strategy
description: "Build a Meta Ads plan for a business from its budget, margins and goal: objective, campaign structure, budget split, audience, creative needs, targets and a first 90 days, for B2C or B2B. Use when someone wants to start Meta, Facebook or Instagram ads, restructure an account, or asks whether Meta is worth it for them."
---

# Meta Strategy

Start with whether it can pay. Then use the fewest campaigns that do the job.

Read `references/meta-facts.md` before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/meta_math.py limit --order 80 --margin 0.55
python3 SKILL/scripts/meta_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04
python3 SKILL/scripts/meta_math.py plan --monthly 9000 --cost 45
```

`SKILL` is this folder. Shop prices in Europe and the UK usually include VAT. Take it out before you work out profit, or say you assumed it is out. If they have no cost history, do not quote a benchmark as fact. Work backwards: at this budget and this limit, how many customers must it bring, and what conversion rate does that need?

## Build the plan

- **Is Meta right?** It creates demand. If few people could ever buy, or everyone who buys already searches, say so and say what should come first.
- **Structure**: one main campaign with a campaign budget is the default. Add another only for a different goal, a country with its own economics, or a budget that must be fixed. Retargeting as its own campaign needs a reason, since a broad campaign reaches those people too.
- **Event**: the deepest one the budget can feed.
- **Creative**: name the first ads and the reason each could work. It is usually the largest lever left once audiences are broad [House].
- **New and existing customers**: exclude or report them apart, or the results will flatter.
- **90 days**: a short table of date, what must be true, and what happens if it is not. State the money or cash gap they carry until repeat orders arrive. Include the money limit at which they stop.
- **B2B or long sales**: judge by qualified leads first, then by customers after one full sales cycle. Leads from another channel, above all search, usually close better than Meta leads. Set the early limits on a lower close rate, and show what a lead may cost at each rate.
- **Special Ad Category**: check it before anything else for housing, jobs and finance.

Give the settings in a table they can copy into Ads Manager.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

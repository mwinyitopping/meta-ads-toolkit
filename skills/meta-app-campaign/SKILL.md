---
name: meta-app-campaign
description: "Plan, build or fix Meta app promotion campaigns for iPhone and Android: installs, in-app events or value, budgets, iOS SKAdNetwork limits, creative volume and measurement. Use when someone wants app installs, trials or in-app purchases from Facebook or Instagram, or asks why Meta, the app store and their measurement tool disagree."
---

# Meta App Campaign

An install is a cost. Judge the campaign on what people do after it.

Read `references/meta-facts.md`, sections 2, 5 and 12, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/meta_math.py limit --order 30 --margin 0.7
python3 SKILL/scripts/meta_math.py plan --monthly 12000 --cost 22
```

`SKILL` is this folder. For subscriptions, `--order` is what a payer brings in over the time you can wait, and margin is after store fees. The most you can pay per install is that profit times the share of installs that pay. Use the share for paid installs from this platform, not for all users.

## Build

- **Goal**: the deepest event that can reach about 50 a week per ad set. Usually trial start or registration first, purchase later, value only when order values differ. Optimizing for installs finds people who install.
- **iPhone and Android apart**, because cost, tracking and value differ. On iPhone, plan the few campaigns SKAdNetwork allows before creating any.
- **Structure**: one campaign per system and region. More only for a different event or market.
- **Creative**: this is the main lever. Real screens and the first useful moment, in many different ideas. Say what each one shows in the first 3 seconds.
- **B2B apps**: if a company buys after one person installs, install ads reach users, not buyers. Compare with a leads campaign.

## When numbers disagree

Meta, the measurement tool, the store and your own database count different things at different times. Say what each counts, pick the one tied to money for decisions, and never add SKAdNetwork and Aggregated Event Measurement together. For the total, compare all paid users from every source with total spend.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

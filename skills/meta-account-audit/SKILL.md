---
name: meta-account-audit
description: "Audit a Meta Ads account (Facebook and Instagram) from an export or a description, and return what is wrong, what to do with each campaign and what to fix first. Use when someone asks to audit, review or diagnose Meta Ads, or asks why cost per result rose, why ads stopped spending or delivering, or whether to kill, keep or scale a campaign."
---

# Meta Account Audit

Find the one or two problems that explain most of the loss. A long list of small ones hides them.

Read `references/meta-facts.md` before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

With an Ads Manager export:

```
python3 SKILL/scripts/meta_math.py read report.csv --target 40
```

`SKILL` is this folder. It adds up rows, gives each cost a 90% range, flags ad sets under 50 results a week, and says which are clearly over or under target. Work out the target with `meta_math.py limit` when they gave margins or close rates but no target.

## Look in this order

1. **Can the numbers be trusted?** Compare Meta's results with orders or leads in their own system, for the same dates. More in Meta than in the store often means the pixel and the Conversions API are both counted, or view-through is included. A sudden jump in results with flat sales is a tracking change, not a win.
2. **Are like results compared?** Different result types, attribution settings or attribution models in one table cannot be ranked. Retargeting and past customers look cheap because many would have bought anyway.
3. **When did it change?** Line up the date with edits, budget moves, new ads, offers, price and season. Split the change into cost per 1,000 views, click rate and conversion rate. Each one points to a different cause: auction, ad or page.
4. **Is the structure starving itself?** Many ad sets far under 50 results a week. With a campaign budget, judge the campaign and not the ad set.
5. **Is money going to something that cannot pay?** Use the range, not the average. Little data means unproven, not bad.
6. **Is it the ads?** Rising frequency with falling click rate. Meta's fatigue status compares with your own past ads.

## Decide per campaign

Keep, fix, stop, or wait for data. Give the reason and the money at stake. Money from what you stop goes only where the **extra** sales will pay. If the best option is only at break-even, leave it unspent and say so. For retargeting and past customers, propose a small holdout before giving them more. Do not stop many things at once, or nobody will know what worked.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

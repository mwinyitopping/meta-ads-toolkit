---
name: meta-incrementality-test
description: "Find out whether Meta ads cause sales or only take credit: plan and read conversion lift tests, holdouts and area tests, say how long they need, and turn the result into a budget decision. Use when someone doubts Meta's reported ROAS, asks if retargeting really works, whether to cut Meta, or shares lift test or holdout results."
---

# Meta Incrementality Test

Ask what decision the answer would change. If nothing would change, do not run a test.

Read `references/meta-facts.md`, sections 8 and 15, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Plan

```
python3 SKILL/scripts/meta_math.py lift-plan --weekly 400 --holdout 0.1 --lift 0.1
```

`SKILL` is this folder. `--weekly` is everyone in the targeted audience who buys in a week, with or without an ad. Use total sales as a stand-in and say so. If the test needs longer than they can wait, say it cannot answer the question, then offer a bigger holdout, a more frequent event, or an area test.

Choose:
- **Conversion lift** if Experiments offers it. One test over the whole account first.
- **Area test**: ads off, or up, in some areas and unchanged in similar ones. Works without Meta, and counts store and phone sales. Needs many areas or steady weekly sales.
- **Turning everything off for a week** is weak: a season or a sale can hide the answer, and late sales from earlier ads count as "no ads".

Write down before the start: the audience, the dates, the event, who may change what, and the action for each result. Nobody edits the campaigns during it.

## Read

```
python3 SKILL/scripts/meta_math.py lift-read --test-people 900000 --test-buyers 2100 --holdout-people 100000 --holdout-buyers 205 --spend 30000 --profit 44
```

- Lead with buyers caused, cost per extra buyer, and the range. Compare with **profit** per buyer.
- A range that includes zero means not known. It does not mean the ads fail.
- Meta calls a lift result reliable at 90%, and an A/B winner at only 65%. An A/B test compares two ads. It never shows that either one caused sales.
- Compare with what Ads Manager claimed for the same dates. The ratio corrects reports for this campaign type and season only. Repeat it within a year [House].
- An average result does not say what the last part of the budget earns. A second test at a lower budget does.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

---
name: meta-creative-testing
description: "Plan Meta ad creative and creative tests, and read the results: what to test first, how many ads a budget can judge, briefs and ad copy for Facebook and Instagram, whether a winner is real, and what to do about ad fatigue. Use when someone asks for Meta, Facebook or Instagram ad ideas, copy, hooks or briefs, asks which ad won, or says their ads are worn out."
---

# Meta Creative Testing

New ads should differ in the reason to buy, not in the button colour.

Read `references/meta-facts.md`, section 7, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## If they ask which ad won

```
python3 SKILL/scripts/meta_math.py read ads.csv --target 40
python3 SKILL/scripts/meta_math.py compare --a-spend 900 --a-results 31 --b-spend 880 --b-results 19
```

`SKILL` is this folder. Compare on the result that pays, not on click rate. Meta chooses who sees each ad in an ad set, so an ad with little spend was not proven bad, and one with most of the spend was not proven best. When a decision is expensive, use Meta's A/B test, which splits people evenly. Its 65% confidence for a winner is a low bar, so ask for more before a costly choice. For a promising ad with few results, plan a fair try: its own fixed budget or an A/B test, enough money for about 20 results at the most they can pay, and the cost at which it stops or wins. If you pick the best of many ads, expect its cost to rise later, because part of the lead was luck.

## If they ask what to test

- Work out how many ads the budget can judge. About 20 to 30 results per ad only shows large gaps [House]. Fewer, more different ads beat many small variations.
- Take angles from customer words, reviews, sales calls and objections. If they gave none, write from what they did give and mark what needs proof.
- Order: the angle or offer first, then the opening, then the format, then wording.
- Say in advance what result ends the test, and when.

## If they ask for ads

Write them, ready to paste: primary text, headline, description, and what the image or video shows in the first seconds. Aim for 125, 40 and 25 characters where the idea allows, and put the main point before the cut. Supply 4:5 and 9:16.

- **B2C**: the product in use, the price or offer, one proof.
- **B2B**: name the job or the problem in the opening so the wrong people scroll past. Price or company size in the ad lowers lead volume and saves sales time.
- Never invent reviews, numbers or guarantees. Do not say or imply that you know something personal about the reader, such as a health or money problem.
- Say which Advantage+ creative changes to turn off when wording or images are regulated or must stay exact.

## If ads are worn out

Check that it is fatigue: frequency up, click rate down, cost up, same audience and same offer. Keep the old ad running while a new one proves itself. A new ad in an ad set restarts learning, so add them in batches.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

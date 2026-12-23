---
name: meta-ad-copy
description: "Write Meta ads ready to paste for Facebook and Instagram, for B2B or B2C: primary text, headlines, descriptions, and a brief for the image or video, with checks on length, claims and personal attribute policy. Use when someone asks for Facebook or Instagram ad copy, captions, hooks, headlines or variations, or wants their Meta ad text checked."
---

# Meta Ad Copy

Write from what customers say and what the business can prove. Each ad gets a different reason to buy.

Read `references/meta-facts.md`, sections 7 and 10, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Write

1. Find the reasons: the problem, the result, the doubt that stops people, the proof, the offer. Use the customer's own words when they gave some.
2. Pick as many reasons as the budget can test, usually 3. For each: primary text, headline, description, button, and what the image or video shows first.
3. Put the point in the first 125 characters. Longer text is fine after that if the product needs explaining. Aim for 40 in the headline and 25 in the description.
4. **B2C**: product in use, price or offer, one proof, one reason to act now that is true.
5. **B2B**: name the job or the problem so the wrong people scroll past. Price or company size in the ad costs leads and saves sales time.

Good copy sounds like a person who knows the product. Cut openings that could belong to any brand, stacked adjectives, and questions with an obvious answer.

## Check

```
python3 SKILL/scripts/check_copy.py ads.csv
```

`SKILL` is this folder. Columns: name, primary_text, headline, description. It counts characters and flags wording to read again. It misses things, so also read each ad and ask: does this say we know something private about the reader? Can they prove every number? Rewrite what fails, and say what you changed.

- Never invent reviews, numbers, discounts or deadlines. Put a clear gap such as [number of customers] where proof is needed.
- Regulated product, exact wording or legal line: say which Advantage+ creative text and image changes to turn off.

Hand over a table to paste, one line on what each ad tests, and which to run first.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

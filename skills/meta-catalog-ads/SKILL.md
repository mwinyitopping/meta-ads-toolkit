---
name: meta-catalog-ads
description: "Set up, check or fix Meta catalog ads (Advantage+ catalog ads, dynamic product ads): product feed errors, catalog match rate, product sets, pixel events, retargeting and prospecting with products. Use when someone shares a product feed, their catalog ads show the wrong products or do not deliver, or they want dynamic ads for a shop, travel or listings."
---

# Meta Catalog Ads

Fix the feed and the matching first. No campaign setting repairs a product Meta cannot match.

Read `references/meta-facts.md`, sections 8 and 11, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Check the feed

```
python3 SKILL/scripts/check_feed.py feed.csv --event-ids ids.txt
```

`SKILL` is this folder. `ids.txt` is optional: product IDs the pixel sent, one per line. It gives the match rate and says why misses happen, most often a variant ID in one place and a group ID in the other.

List the fixes by how many products or how much revenue each one touches, with the exact field and an example of the right value. Say what the feed cannot show, such as wrong prices or stock on the live site.

## Plan the ads

- **Products**: all products, unless margin or stock says otherwise. Leave out items that lose money at the going cost per purchase. Work that out with `meta_math.py limit --order 80 --margin 0.55`.
- **Split product sets** only when a group needs its own target or budget. Many small sets starve each other.
- **People who viewed or added to cart**: exclude recent buyers, and set the window to how long people take to decide. Small budget, because many would buy anyway. Do not judge it on reported ROAS alone.
- **New people**: broad audience, purchase as the event.
- **Look**: the feed image is the ad. Lifestyle images, a price or a rating often do more than a new campaign. Check cropping before launch.
- **B2B**: works for parts, supplies and equipment with a price or a quote request. With few products or long sales, normal ads do better.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

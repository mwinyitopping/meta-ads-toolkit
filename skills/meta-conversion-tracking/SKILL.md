---
name: meta-conversion-tracking
description: "Plan, check or fix conversion tracking for Meta Ads: Meta Pixel, Conversions API, event deduplication, match quality, CRM and offline events, attribution settings and incremental attribution. Use when Meta shows more or fewer sales than the store, GA4 or CRM, when events are doubled or missing, or when someone asks what to track, which attribution setting to use, or how to connect HubSpot, Typeform, Calendly, Contact Form 7, WPForms or Marketo."
---

# Meta Conversion Tracking

Decide what event Meta should chase, send it once, and know why Meta's number differs from theirs.

Read `references/meta-facts.md`, sections 8 and 9, before stating any Meta rule.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## When the numbers disagree

Meta, GA4 and the store count different things, so they will never match. Find the part of the gap that is wrong, not all of it.

| What you see | Look at |
|-|-|
| Meta near double the store | Pixel and API without a matching `event_id`, or an event on a page people reload |
| Meta well above, not double | View-through and engage-through counted, one order claimed by several channels, or a different date: Meta can credit the day of the ad and not the day of the sale |
| Meta above **all** store orders | Always a fault. Attribution cannot create orders |
| Meta below what it was | Pixel only, consent banner, a changed checkout, or events sent late |
| Leads match, customers do not | A quality problem, not tracking |
| Total value wrong, count right | Currency, tax, shipping or a fixed value in the tag |

Compare by event ID or order ID for one day before changing anything. Say how large each cause is when the data allows it.

## Setting it up

Write a table they can hand to a developer: event, when it fires, value and currency, `event_id` source, sent by pixel, API or both, and the test that proves it. Fire Purchase from the confirmed order, not from the thank you page alone. One event per campaign goal.

- **Form or booking tool** (HubSpot, Typeform, Calendly, Contact Form 7, WPForms, Marketo Engage or another): give the steps for their tool from `references/form-tools.md`, with the links, one method per form, and the one submission check at the end of that file. Do not write tracking code for a tool that has a built-in connection.
- **Which idea brought the sale, across channels?** Add a campaign ID as `references/campaign-id.md` describes.
- Send customer details only with consent and hashed as Meta requires. Health, financial and other sensitive details must not be sent.
- For long sales cycles, send CRM stages. The stage to bid on must be quick and frequent enough.

## Attribution

Pick one setting and keep it, so that results can be compared over time. Changing it changes reported cost without changing sales. A 1-day view result is the weakest evidence. Incremental attribution is still a model. Only a holdout test shows what the ads caused.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

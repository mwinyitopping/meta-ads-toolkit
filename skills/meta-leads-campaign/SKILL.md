---
name: meta-leads-campaign
description: "Plan or fix Meta lead generation for B2B or B2C: instant forms or website, form questions, qualified leads, sending CRM stages back to Meta, lead quality, follow-up and cost per customer. Use when someone runs or wants Facebook or Instagram lead ads, gets cheap but bad leads, or wants Meta to optimize for qualified leads or customers."
---

# Meta Leads Campaign

Judge cost per customer. Cost per lead rewards the easiest form, not the best buyer.

Read `references/meta-facts.md`, sections 5, 6 and 9, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/meta_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04 --lead-cost 40
python3 SKILL/scripts/meta_math.py plan --monthly 9000 --cost 45
```

`SKILL` is this folder. Use the close rate of leads **from Meta**, for each form or campaign. The rate across all sources is usually higher, because referrals and search leads close better. Count only leads old enough to have closed.

## Build

- **Goal**: qualified leads if they meet Meta's volume, timing and rate conditions. Otherwise leads, with a harder form, and send the CRM stages anyway so that data builds up. Say which condition fails.
- **Which stage**: the deepest one that is frequent enough and quick enough. A sale that takes 90 days cannot be the signal.
- **Form or website**: an instant form is quicker to fill, so it usually brings more and weaker leads. Test both on cost per qualified lead.
- **Questions**: ask only what changes who calls them or whether anyone does. One or two that disqualify beat six that describe. Write the actual questions and answers. For fake details, use Higher intent or phone verification, and expect fewer leads.
- **Audience**: broad with suggestions, a location control, and current customers excluded. For B2B, let the ad and the form do the filtering, because Meta's job data is thin.
- **Follow-up**: name who contacts the lead, how fast and what they say. Slow follow-up looks exactly like bad leads. Check it before blaming the ads.

## Fix bad leads

Work backwards: share contacted, share reached, share qualified, share won. The step with the fall tells you whether it is speed, fake details, fit or sales. Change the ad or form only if it is fit.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

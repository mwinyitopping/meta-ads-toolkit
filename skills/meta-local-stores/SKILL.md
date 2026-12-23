---
name: meta-local-stores
description: "Plan Meta ads for shops, restaurants, clinics, gyms, dealers and other places people visit: store locations and radius, omnichannel ads that count in-store sales, offline sales uploads, local budgets, and proving that ads bring visits. Use for local business ads on Facebook or Instagram, multi-location or franchise accounts, or in-store sales from Meta."
---

# Meta Local and Stores

Pick the approach by what you can measure: store sales matched to people, bookings, or nothing.

Read `references/meta-facts.md`, sections 6 and 14, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Choose

- **You sell online and in stores, and can send store sales with email or phone daily**: omnichannel ads. Check the share of store sales that carry contact details first. Meta only sees those, so scale up its results by hand only as an estimate and say so.
- **You take bookings, calls or quotes**: a leads, calls or messages campaign inside a tight area. Judge on kept appointments.
- **Walk-in only**: awareness with store locations, or a simple offer people name at the till. Expect no reliable figure from Meta.

## Get the numbers

```
python3 SKILL/scripts/meta_math.py limit --order 60 --margin 0.6 --repeat 4
python3 SKILL/scripts/meta_math.py plan --monthly 1500 --cost 12
```

`SKILL` is this folder. For places people return to, count the visits you can wait for, not a lifetime guess.

## Build

- **Area**: how far customers really travel, from postcodes or bookings. Turn off the option that reaches people elsewhere in the country. A small area plus a big budget means the same people see the ad too often: work out spend per person a month.
- **Several locations**: one campaign with store sets, budgets by the capacity to take more customers. Separate campaigns only for a different offer or a franchisee paying their own way. Keep names consistent.
- **Ad**: the place, the area name, the reason to come this week, and the next step. Real photos of the place.
- **B2B local**, such as trade counters and contractors: a short form or a call beats a visit goal.

## Prove it

Use matched areas: ads in some, none in similar ones, same weeks, compare total sales with before. With few locations or weekly swings bigger than the likely effect, say it cannot be proven and pick a spending limit instead.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

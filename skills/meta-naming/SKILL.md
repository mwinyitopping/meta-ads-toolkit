---
name: meta-naming
description: "Create names for Meta campaigns, ad sets and ads that reports and other tools can read, and a rename list for an existing account. Use when someone asks how to name Facebook or Instagram campaigns, standardize names, or line up Meta with Google Ads or LinkedIn reporting."
---

# Meta Naming

Meta does not require any format. This one is [House], and it matches [google-ads-toolkit](https://github.com/mwinyitopping/google-ads-toolkit), [linkedin-ads-toolkit](https://github.com/mwinyitopping/linkedin-ads-toolkit) and [growth-marketing-toolkit](https://github.com/mwinyitopping/growth-marketing-toolkit), so results can be compared across platforms.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Campaign

```
Type | Mode | Segment | Market
```

| Part | Values |
|-|-|
| Type | `Sales`, `Leads`, `App`, `Traffic`, `Engagement`, `Awareness` (Meta's objectives) |
| Mode | `AdvPlus` (Advantage+ on), `Manual`, `Catalog`, `Forms`, `Website`, `Messages`, `Calls`, `Stores`, `Video` |
| Segment | Shared by all platforms: `Prospecting`, `Retargeting`, `Brand`, or a product line. Join two with a hyphen: `Prospecting-Footwear` |
| Market | Shared by all platforms: ISO country code (`US`, `GB`), a city or region, two or three countries joined (`ES-PT`), or `MultiMarket` for more. Use one level for a client: do not mix `AE` and `Dubai` |

Mode holds the one fact that matters most when comparing. For leads that is where the lead is given. For sales it is catalog, Advantage+ or manual. Example: `Sales | AdvPlus | Prospecting | US`.

The separator is space, pipe, space. The name sits on the campaign because that is where the budget is usually set and judged. Agencies put a client code first. Tests add `| TEST | Variable | YYYYMM`.

## Ad set and ad

```
Ad set:  Audience | Event            Broad | Purchase
Ad:      Angle | Format | Version    SlowReports | Video | v1
```

Name the angle in plain words. It is the part people will want to add up later.

If the same idea runs in several channels, give it one ID and put it last in the ad name: `SlowReports | Video | v1 | idea014`. The other names stay as they are. `references/campaign-id.md` has the link, form and CRM steps. Offer it when they ask which idea brings customers, not every time.

## Rules

- Mark anything you had to guess as `TBC` in the name and list it. Do not fill it in quietly.
- No budgets or targets in names. They go stale.
- Use `GB`, not `UK`. One spelling for each value.
- If a rule or a report acts on a word in a name, the new name must keep that behaviour, or say exactly what to change first. An automated rule that pauses or raises budgets comes first.
- Give the finished names and a table of old name, new name and what reads it. Before renaming, check dashboards, automated rules and URL parameters that insert the campaign name. Keep the campaign ID with both names so it can be reversed.
- If they already have a consistent system, extend it. Do not replace it.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

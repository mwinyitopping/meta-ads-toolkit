---
name: meta-budget-and-bidding
description: "Set budgets, bid strategies and targets for Meta Ads, with the maths: daily budget, campaign or ad set budget, highest volume, cost per result goal, ROAS goal or bid cap, how to scale without breaking results, whether spend will land on budget, and how to get out of learning limited. Use for any question about Meta Ads budget, bidding, pacing, scaling, CPA or ROAS targets, or the learning phase."
---

# Meta Budget and Bidding

Give one setting and one number, checked against what a customer is worth.

Read `references/meta-facts.md`, sections 2 to 4, before stating any Meta rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/meta_math.py limit --order 80 --margin 0.55
python3 SKILL/scripts/meta_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04 --lead-cost 40
python3 SKILL/scripts/meta_math.py plan --monthly 9000 --cost 45
python3 SKILL/scripts/meta_math.py pace --budget 9000 --spent 4200 --day 14 --days 31 --daily 380
```

`SKILL` is this folder. `limit` gives the most a purchase or lead can cost. `plan` gives results per week, how many ad sets the budget can feed, and the most Meta can spend in a day. `pace` says where the month will end and the daily amount that lands on budget.

## Choose

- **Highest volume** when the full budget should be spent and cost is comfortably under the limit.
- **Cost per result goal** when there is a hard limit and enough volume. It protects cost by spending less. A goal far below today's cost mostly stops delivery.
- **ROAS goal** when order values differ a lot. A target of 1.00 loses money for almost every shop.
- **Bid cap** only for someone who manages bids closely. It is not a cost target.

## Pace

Give one forecast and one daily amount to type in, for a person to approve. Before raising a budget to catch up, ask what the extra money buys: if cost per result is already near the limit, ending under budget is the better result. If spend is well below the daily budget, find what holds it back (a cost goal, a small audience, rejected ads).

## Scale

- Judge a raise on the **extra** results, not the average: extra spend divided by extra results. An average of 30 can hide extra customers at 60.
- The "never raise more than 20%" rule is not Meta's. A small step is still sensible [House], because it shows the extra cost before much is spent.
- After a change, wait at least 7 days and allow for late conversions. Do not stack changes.
- If a cost or ROAS goal is holding spend back, more budget does nothing. Move the goal.
- If one ad set cannot reach 50 results a week, combine first, then try a more frequent event. A cheaper event is only worth it if it leads to sales at a steady rate. Being learning limited with good profit is not an emergency.
- For a sale or peak, set the end date and the return plan at the same time.

## Write the answer

You already know Meta Ads well. The facts file and the script are here so that rules and numbers are right. Use them, and think past them.

- Deliver the thing they asked for, finished enough to use today. Lead with one plan and one number per setting.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[Meta]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy or tables they will paste.

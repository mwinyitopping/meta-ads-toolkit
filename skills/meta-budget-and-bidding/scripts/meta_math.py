"""Budget, target and comparison maths for Meta Ads. Standard library only.

  python3 meta_math.py limit --order 80 --margin 0.55 [--repeat 1.3]
  python3 meta_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04 [--lead-cost 40]
  python3 meta_math.py plan --monthly 9000 --cost 45
  python3 meta_math.py read report.csv [--target 40] [--days 30]
  python3 meta_math.py compare --a-spend 900 --a-results 31 --b-spend 880 --b-results 19

Edit the copy in shared/, then run ./sync-shared.sh.
"""
import argparse
import csv
import math
import sys
from datetime import date

LEARNING = 50      # Meta: about 50 results a week per ad set
GENERAL = 10       # Meta: daily budget of 10 times the average cost per result
COST_GOAL = 5      # Meta: daily budget of 5 times a cost per result goal
DAYS_IN_MONTH = 30.4

COLUMNS = {
    "campaign": ("campaign name", "campaign"),
    "adset": ("ad set name", "ad set", "adset name", "adset"),
    "ad": ("ad name", "ad"),
    "spend": ("amount spent", "spend", "cost"),
    "results": ("results", "result", "purchases", "leads", "conversions"),
    "start": ("reporting starts",),
    "end": ("reporting ends",),
}


class InputError(ValueError):
    pass


def poisson_cdf(k, mean):
    if k < 0:
        return 0.0
    if mean <= 0:
        return 1.0
    return min(1.0, math.fsum(math.exp(i * math.log(mean) - mean - math.lgamma(i + 1))
                              for i in range(int(k) + 1)))


def solve(fn, low, high):
    """Find x where fn falls to zero. fn must be decreasing."""
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if fn(mid) > 0 else (low, mid)
    return (low + high) / 2


def result_range(k, level=0.90):
    """Exact Poisson range for the true number of results behind a count of k."""
    tail, top = (1 - level) / 2, k + 10 * math.sqrt(k + 1) + 20
    high = solve(lambda m: poisson_cdf(k, m) - tail, 0, top)
    low = 0.0 if k == 0 else solve(lambda m: poisson_cdf(k - 1, m) - (1 - tail), 0, top)
    return low, high


def cost_range(spend, k):
    low, high = result_range(k)
    return spend / high, (spend / low if low > 0 else math.inf)


def compare(spend_a, res_a, spend_b, res_b):
    """Chance of a gap this large if both had the same true cost per result (two sided)."""
    n, share = res_a + res_b, spend_a / (spend_a + spend_b)
    if n == 0:
        return 1.0
    logs = [math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
            + i * math.log(share) + (n - i) * math.log(1 - share) for i in range(n + 1)]
    seen = logs[res_a]
    return min(1.0, math.fsum(math.exp(x) for x in logs if x <= seen + 1e-9))


def limit(args):
    if (args.order is None) == (args.deal is None):
        raise InputError("give either --order (a shop) or --deal with --close-rate (leads)")
    if not 0 < args.margin <= 1:
        raise InputError("--margin is a share, such as 0.55 for 55%")
    if args.order is not None:
        profit = args.order * args.margin * args.repeat
        print(f"Profit before ads per customer: {profit:.2f}")
        print(f"Break-even cost per purchase: {profit:.2f}")
        print(f"Break-even ROAS on the first order: {1 / (args.margin * args.repeat):.2f}")
        if args.repeat != 1:
            print(f"  counts {args.repeat} orders per customer. On first orders alone it is {1 / args.margin:.2f}")
    else:
        if not args.close_rate or not 0 < args.close_rate <= 1:
            raise InputError("--deal needs --close-rate as a share, such as 0.04")
        per_lead = args.deal * args.margin * args.close_rate - args.lead_cost
        print(f"Profit before ads per lead: {args.deal * args.margin * args.close_rate:.2f}")
        if args.lead_cost:
            print(f"After {args.lead_cost:.2f} of sales time per lead: {per_lead:.2f}")
        if per_lead <= 0:
            print("No cost per lead can pay at this close rate.")
            return
        print(f"Break-even cost per lead: {per_lead:.2f}")
    print("At break-even the ads make no profit, so set the target below it.")


def plan(args):
    if (args.monthly is None) == (args.daily is None):
        raise InputError("give either --monthly or --daily")
    daily = args.daily if args.daily is not None else args.monthly / DAYS_IN_MONTH
    weekly = daily * 7 / args.cost
    print(f"Daily budget: {daily:.2f}   Expected results: {weekly:.1f} a week, {daily * DAYS_IN_MONTH / args.cost:.0f} a month")
    print(f"Ad sets that can each reach about {LEARNING} results a week: {int(weekly // LEARNING)}")
    print(f"Daily budget for one ad set to reach {LEARNING} a week: {LEARNING / 7 * args.cost:.2f}")
    print(f"Meta's general rule, {GENERAL} times the cost: {GENERAL * args.cost:.2f} a day")
    print(f"Meta's rule with a cost goal, {COST_GOAL} times the goal: {COST_GOAL * args.cost:.2f} a day")
    print(f"Most Meta can spend: {daily * 1.75:.2f} in one day, {daily * 7:.2f} from Sunday to Saturday")
    if weekly < LEARNING:
        need = args.cost * weekly / LEARNING
        print(f"One ad set would likely show Learning limited. An event costing {need:.2f} or less would reach {LEARNING} a week.")


def number(text):
    clean = "".join(c for c in str(text or "") if c.isdigit() or c in ".-")
    if clean in ("", "-", "."):
        return 0.0
    try:
        return float(clean)
    except ValueError:
        raise InputError(f"cannot read the number {text!r}. Export with a dot for decimals")


def load(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    except OSError as error:
        raise InputError(f"cannot open {path}: {error.strerror}")
    if not rows:
        raise InputError("the file has no rows")
    found = {}
    for key, names in COLUMNS.items():
        for name in names:
            match = [h for h in rows[0] if h and h.lower().split(" (")[0].strip() == name]
            if match:
                found[key] = match[0]
                break
    for key in ("spend", "results"):
        if key not in found:
            raise InputError(f"no {key} column. Found: {', '.join(h for h in rows[0] if h)}")
    if not {"campaign", "adset", "ad"} & set(found):
        raise InputError("no campaign, ad set or ad name column")
    return rows, found


def period(rows, found, days):
    if days:
        return days
    if "start" in found and "end" in found:
        try:
            spans = {(r[found["start"]], r[found["end"]]) for r in rows if r[found["start"]]}
            if len(spans) == 1:
                start, end = spans.pop()
                return (date.fromisoformat(end) - date.fromisoformat(start)).days + 1
        except (TypeError, ValueError):
            pass
    raise InputError("say how many days the report covers with --days")


def read(args):
    rows, found = load(args.file)
    days = period(rows, found, args.days)
    level = next(k for k in ("ad", "adset", "campaign") if k in found)
    totals = {}
    for row in rows:
        parts = [(row.get(found[k]) or "").strip() for k in ("campaign", "adset", "ad") if k in found]
        if not parts[-1]:
            continue  # Ads Manager adds a total row with no name
        spend, results = totals.get(tuple(parts), (0.0, 0.0))
        totals[tuple(parts)] = (spend + number(row[found["spend"]]), results + number(row[found["results"]]))
    print(f"{len(totals)} rows at {level} level over {days} days. Ranges are 90% ranges.")
    all_spend = all_results = 0
    for name, (spend, results) in sorted(totals.items(), key=lambda x: -x[1][0]):
        all_spend, all_results = all_spend + spend, all_results + results
        k = int(round(results))
        low, high = cost_range(spend, k)
        cost = f"{spend / k:.2f}" if k else "none"
        top = "no upper limit" if math.isinf(high) else f"{high:.2f}"
        line = f"- {' > '.join(name)}: spent {spend:.2f}, {k} results, cost {cost} (range {low:.2f} to {top})"
        if level == "adset":
            weekly = results * 7 / days
            line += f", {weekly:.1f} results a week" + ("" if weekly >= LEARNING else f", under {LEARNING}")
        if args.target and spend:
            line += ", " + ("clearly over target" if low > args.target
                            else "clearly under target" if high < args.target
                            else "too close or too little data to call against target")
        print(line)
    if all_results:
        print(f"Total: spent {all_spend:.2f}, {all_results:.0f} results, cost {all_spend / all_results:.2f}")
    print("Results are what Meta reports. If rows count different result types, do not add or compare them.")


def show_compare(args):
    if min(args.a_spend, args.b_spend) <= 0 or min(args.a_results, args.b_results) < 0:
        raise InputError("spend must be above zero and results cannot be negative")
    for name, spend, k in (("A", args.a_spend, args.a_results), ("B", args.b_spend, args.b_results)):
        low, high = cost_range(spend, k)
        cost = f"{spend / k:.2f}" if k else "no results"
        top = "no upper limit" if math.isinf(high) else f"{high:.2f}"
        print(f"{name}: cost per result {cost}, 90% range {low:.2f} to {top}")
    p = compare(args.a_spend, args.a_results, args.b_spend, args.b_results)
    print(f"Chance of a gap this large from luck alone: {p:.1%}")
    print("Reading: " + ("unlikely to be luck." if p < 0.05 else "could be luck. Do not call a winner."))
    print("In a normal ad set Meta chooses who sees each ad, so this is a hint. Only an A/B test splits people evenly.")


def positive(text):
    value = float(text)
    if not value > 0 or math.isinf(value):
        raise argparse.ArgumentTypeError("must be above zero")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("limit", help="the most a purchase or lead can cost")
    c.add_argument("--order", type=positive), c.add_argument("--deal", type=positive)
    c.add_argument("--margin", type=positive, required=True, help="share left after costs, before ads")
    c.add_argument("--repeat", type=positive, default=1, help="orders per customer in the time you can wait")
    c.add_argument("--close-rate", type=positive), c.add_argument("--lead-cost", type=float, default=0)
    c.set_defaults(run=limit)
    c = sub.add_parser("plan", help="what a budget can support")
    c.add_argument("--monthly", type=positive), c.add_argument("--daily", type=positive)
    c.add_argument("--cost", type=positive, required=True, help="cost per result")
    c.set_defaults(run=plan)
    c = sub.add_parser("read", help="read an Ads Manager export")
    c.add_argument("file"), c.add_argument("--target", type=positive), c.add_argument("--days", type=int)
    c.set_defaults(run=read)
    c = sub.add_parser("compare", help="is one really cheaper?")
    for side in "ab":
        c.add_argument(f"--{side}-spend", type=float, required=True)
        c.add_argument(f"--{side}-results", type=int, required=True)
    c.set_defaults(run=show_compare)
    args = parser.parse_args()
    try:
        args.run(args)
    except InputError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()

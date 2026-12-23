"""Check a Meta product feed (CSV or tab separated) before upload. Standard library only.

  python3 check_feed.py feed.csv [--event-ids ids.txt]

ids.txt holds product IDs your pixel sent, one per line, to work out the match rate.
"""
import argparse
import csv
import re
import sys
from collections import Counter

FIELDS = ("id", "title", "description", "availability", "condition", "price", "link", "image_link", "brand")
STOCK = {"in stock", "out of stock", "preorder", "available for order", "discontinued"}
CONDITION = {"new", "refurbished", "used", "used_like_new", "used_good", "used_fair", "cpo", "open_box_new"}
PRICE = re.compile(r"^(\d+(?:\.\d+)?) ([A-Z]{3})$")


def load(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            head = handle.readline()
            handle.seek(0)
            rows = list(csv.DictReader(handle, delimiter="\t" if head.count("\t") > head.count(",") else ","))
    except OSError as error:
        sys.exit(f"Error: cannot open {path}: {error.strerror}")
    if not rows or "id" not in rows[0]:
        sys.exit("Error: the file needs a first row with field names, including id")
    return [{k.strip(): (v or "").strip() for k, v in row.items() if isinstance(k, str) and not isinstance(v, list)} for row in rows]


def check(rows):
    """Return {problem: [ids]} for blocking problems and for ones that only weaken ads."""
    errors, warnings, seen, currencies = {}, {}, Counter(r["id"] for r in rows), Counter()
    def add(where, text, row):
        where.setdefault(text, []).append(row["id"] or "(no id)")
    for row in rows:
        get = lambda name: row.get(name, "")
        for name in FIELDS:
            if not get(name) and name != "brand":
                add(errors if name in ("id", "price", "link", "image_link", "availability", "title") else warnings, f"no {name}", row)
        if get("id") and seen[get("id")] > 1:
            add(errors, "the same id more than once", row)
        if not (get("brand") or get("gtin") or get("mpn")) and get("identifier_exists").lower() not in ("no", "false"):
            add(errors, "no brand, gtin or mpn, and identifier_exists is not no", row)
        price = PRICE.match(get("price"))
        if price:
            currencies[price[2]] += 1
        elif get("price"):
            add(errors, "price is not written like 7.99 USD", row)
        if get("sale_price"):
            sale = PRICE.match(get("sale_price"))
            if not sale:
                add(errors, "sale_price is not written like 7.99 USD", row)
            elif price and float(sale[1]) >= float(price[1]):
                add(errors, "sale_price is not below price", row)
            if not get("sale_price_effective_date"):
                add(warnings, "sale_price has no end date, so it stays on until removed", row)
        if get("availability") and get("availability").lower() not in STOCK:
            add(errors, "availability is not a value Meta lists", row)
        if get("condition") and get("condition").lower() not in CONDITION:
            add(warnings, "condition is not a value Meta lists", row)
        for name in ("link", "image_link"):
            if get(name) and not get(name).lower().startswith(("http://", "https://")):
                add(errors, f"{name} does not start with http", row)
        if re.search(r"utm_(source|campaign|medium)=google|gclid|GoogleDyn", get("link"), re.I):
            add(warnings, "link carries Google tracking, so sales would be credited to Google", row)
        if re.search(r"coming.?soon|placeholder|no.?image", get("image_link"), re.I):
            add(warnings, "image looks like a placeholder", row)
        if len(get("title")) > 200:
            add(errors, "title over 200 characters", row)
        if get("description") and get("description") == get("title"):
            add(warnings, "description repeats the title", row)
        if re.search(r"<[a-z/][^>]*>", get("description"), re.I):
            add(warnings, "description has HTML in it", row)
    if len(currencies) > 1:
        errors["more than one currency in the feed: " + ", ".join(f"{k} {v}" for k, v in currencies.most_common())] = ["whole feed"]
    return errors, warnings


def show(title, found):
    print(f"\n{title}")
    for text, ids in sorted(found.items(), key=lambda x: -len(x[1])) or [("none", [])]:
        some = ", ".join(ids[:5]) + (f" and {len(ids) - 5} more" if len(ids) > 5 else "")
        print(f"- {text}" + (f": {len(ids)} ({some})" if ids and ids != ["whole feed"] else ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("feed"), parser.add_argument("--event-ids")
    args = parser.parse_args()
    rows = load(args.feed)
    errors, warnings = check(rows)
    out = sum(r.get("availability", "").lower() == "out of stock" for r in rows)
    bad = {i for ids in errors.values() for i in ids} - {"whole feed"}
    print(f"{len(rows)} items, {len(bad)} ids with a problem to fix, {out} out of stock (these do not serve)")
    show("Fix before upload", errors)
    show("Would make ads weaker", warnings)
    if args.event_ids:
        try:
            with open(args.event_ids, encoding="utf-8-sig") as handle:
                sent = [line.strip().strip('"') for line in handle if line.strip() and line.strip().lower() not in ("id", "content_ids")]
        except OSError as error:
            sys.exit(f"Error: cannot open {args.event_ids}: {error.strerror}")
        if not sent:
            sys.exit("Error: the list of event IDs is empty")
        ids, groups = {r["id"] for r in rows}, {r.get("item_group_id") for r in rows} - {"", None}
        hit = sum(s in ids for s in sent)
        print(f"\nMatch rate on id: {hit / len(sent):.0%} of {len(sent)} event IDs. Meta says above 75%, ideally above 90%.")
        lost = [s for s in sent if s not in ids]
        group = sum(s in groups for s in lost)
        folded = {i.lower() for i in ids}
        case = sum(s.lower() in folded for s in lost)
        if group:
            print(f"- {group} of the {len(lost)} misses are group IDs. Send content_type product_group for those, or send the item id.")
        if case:
            print(f"- {case} of the misses differ only in upper or lower case.")
        if len(lost) - group - case > 0:
            print("- Other misses, for example: " + ", ".join(list(dict.fromkeys(s for s in lost if s not in groups and s.lower() not in folded))[:5]))


if __name__ == "__main__":
    main()

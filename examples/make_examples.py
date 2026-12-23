"""Makes the sample files. Both companies are invented. Run: python3 examples/make_examples.py"""
import csv
import random
from pathlib import Path

HERE, R = Path(__file__).resolve().parent, random.Random(11)


def write(name, head, rows):
    with open(HERE / name, "w", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


HEAD = ["Reporting starts", "Reporting ends", "Campaign name", "Ad set name", "Amount spent (USD)", "Results", "Result type"]
write("b2c/report.csv", HEAD, [["2026-11-01", "2026-11-30", *row] for row in (
    ("Sales | AdvPlus | Prospecting | US", "Broad | Purchase", 8400, 236, "Purchases"),
    ("Sales | Manual | Prospecting | US", "Interests-Skincare | Purchase", 2600, 41, "Purchases"),
    ("Sales | Manual | Retargeting | US", "Visitors30d | Purchase", 1900, 118, "Purchases"),
    ("Traffic | Manual | Prospecting | US", "Broad | LinkClick", 1500, 3900, "Link clicks"))])

feed = []
for style in range(1, 11):
    for size in ("30ml", "50ml", "100ml"):
        group = f"SER-{style:02d}"
        feed.append([f"{group}-{size}", f"Daily serum {style:02d}, {size}", f"Light serum number {style:02d} for every day.", "in stock", "new",
                     "28.00 USD", f"https://shop.example/{group.lower()}-{size}", f"https://shop.example/img/{group.lower()}.jpg", "Example Skin", group, ""])
for row in feed[3:6]:
    row[5] = "$28"
feed[8][0] = feed[7][0]
for row in feed[12:15]:
    row[10] = "32.00 USD"
write("b2c/feed.csv", ["id", "title", "description", "availability", "condition", "price", "link", "image_link", "brand", "item_group_id", "sale_price"], feed)
picks = [R.choice(feed) for _ in range(200)]
(HERE / "b2c/pixel_ids.txt").write_text("\n".join(row[9] if R.random() < .4 else row[0] for row in picks) + "\n")

write("b2b/leads.csv", HEAD[:5] + ["Results", "Result type", "Qualified leads (CRM)", "Customers (CRM)"], [["2026-08-01", "2026-10-31", *row] for row in (
    ("Leads | Forms | Prospecting | US", "Checklist | Lead", 9000, 450, "Leads", 27, 2),
    ("Leads | Website | Prospecting | US", "Demo | Lead", 9000, 90, "Leads", 36, 6))])
write("b2b/ads.csv", ["name", "primary_text", "headline", "description"], [
    ["Draft 1", "Are you broke because of freight invoice errors? Guaranteed to fix it overnight.", "The best freight audit software", "Book now"],
    ["Draft 2", "Freight teams: we check every carrier invoice against your contract and list the ones that do not match.", "Check every freight invoice", "See a sample report"]])

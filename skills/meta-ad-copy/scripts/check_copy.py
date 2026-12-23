"""Check Meta ad text for length and for wording that often breaks policy. Standard library only.

  python3 check_copy.py ads.csv

ads.csv has the columns name, primary_text, headline, description. A flag means read it again.
No flag does not mean Meta will approve the ad.
"""
import csv
import re
import sys

LENGTHS = {"primary_text": 125, "headline": 40, "description": 25}  # recommended by Meta, not hard limits
TRAIT = (r"diabet\w*|depress\w*|anxi\w*|adhd|obese|overweight|cancer|disab\w*|infertil\w*|bankrupt\w*|in debt|broke|"
         r"christian|muslim|jewish|hindu|buddhist|gay|lesbian|bisexual|trans\w*|black|hispanic|asian|seniors?|divorced|\d\d years old")
RULES = (
    (re.compile(rf"\b(are you|you are|you're|if you're|as an?|other|fellow)\b[^.?!]{{0,25}}\b({TRAIT})\b", re.I),
     "may imply something personal about the reader"),
    (re.compile(r"\byour (diabetes|depression|anxiety|adhd|cancer|debts?|bankruptcy|credit score|disability|weight problem|age|religion)\b", re.I),
     "may imply something personal about the reader"),
    (re.compile(r"\b(cures?|heals?|eliminates?)\b[^.?!]{0,30}\b(diabetes|herpes|thyroid|psoriasis|cancer|autism|alzheimer|parkinson|als|hiv)\b", re.I),
     "claims to cure a disease on Meta's list"),
    (re.compile(r"\b(guaranteed?|100%|risk[- ]free|miracle|instantly|overnight|best|#1|number one)\b", re.I),
     "needs proof or a condition"),
)


def check(ad):
    notes = []
    for field, most in LENGTHS.items():
        text = (ad.get(field) or "").strip()
        if len(text) > most:
            notes.append(f"{field}: {len(text)} characters, {most} recommended. Shown first: \"{text[:most].rstrip()}\"")
        for pattern, why in RULES:
            for match in pattern.finditer(text):
                notes.append(f"{field}: \"{match[0]}\" {why}")
    return notes


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as handle:
            ads = list(csv.DictReader(handle))
    except OSError as error:
        sys.exit(f"Error: cannot open {sys.argv[1]}: {error.strerror}")
    if not ads or not set(LENGTHS) & set(ads[0]):
        sys.exit("Error: the file needs the columns name, primary_text, headline, description")
    for number, ad in enumerate(ads, 1):
        notes = check(ad)
        sizes = ", ".join(f"{f} {len((ad.get(f) or '').strip())}" for f in LENGTHS)
        print(f"{ad.get('name') or number}: {sizes}" + ("" if notes else ". No flags"))
        for note in notes:
            print(f"  - {note}")


if __name__ == "__main__":
    main()

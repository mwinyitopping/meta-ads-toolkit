"""Run with: python3 tests/test_toolkit.py"""
import math
import random
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "shared"))
import meta_math as mm  # noqa: E402


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / "shared/meta_math.py"), *map(str, args)],
                          capture_output=True, text=True)


def report(text):
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as handle:
        handle.write(text)
    return handle.name


class Maths(unittest.TestCase):
    def test_exact_poisson_range(self):
        # Published exact 90% limits for a count of 10, and for zero
        low, high = mm.result_range(10)
        self.assertAlmostEqual(low, 5.425, 2)
        self.assertAlmostEqual(high, 16.962, 2)
        self.assertAlmostEqual(mm.result_range(0)[1], -math.log(0.05), 3)

    def test_compare(self):
        self.assertAlmostEqual(mm.compare(100, 5, 100, 5), 1.0)
        self.assertAlmostEqual(mm.compare(100, 0, 100, 6), 2 / 64)
        self.assertLess(mm.compare(1000, 80, 1000, 40), 0.001)

    def test_compare_false_alarms(self):
        rng, hits = random.Random(3), 0
        for _ in range(1000):
            a = sum(rng.random() < 0.5 for _ in range(60))
            hits += mm.compare(1, a, 1, 60 - a) < 0.05
        self.assertLess(hits / 1000, 0.06)

    def test_limits(self):
        self.assertIn("Break-even cost per purchase: 44.00", run("limit", "--order", 80, "--margin", .55).stdout)
        self.assertIn("Break-even ROAS on the first order: 1.82", run("limit", "--order", 80, "--margin", .55).stdout)
        out = run("limit", "--deal", 6000, "--margin", .8, "--close-rate", .04, "--lead-cost", 40).stdout
        self.assertIn("Break-even cost per lead: 152.00", out)
        self.assertIn("if half as many close: 56.00", out)

    def test_plan(self):
        out = run("plan", "--daily", 100, "--cost", 10).stdout
        self.assertIn("70.0 a week", out)
        self.assertIn("results a week: 1", out)
        self.assertIn("175.00 in one day, 700.00", out)


    def test_pace(self):
        out = run("pace", "--budget", 9000, "--spent", 4200, "--day", 14, "--days", 31, "--daily", 380).stdout
        self.assertIn("ends at 10660.00", out)
        self.assertIn("282.35 a day for the 17 days left, -26%", out)
        self.assertNotEqual(run("pace", "--budget", 10, "--spent", 5, "--day", 31, "--days", 31).returncode, 0)

    def test_lift_read_covers_the_truth(self):
        # 90% ranges should hold the true lift in about 90% of simulated tests
        rng, inside = random.Random(5), 0
        for _ in range(400):
            test, hold = (round(rng.gauss(m, m ** .5)) for m in (990, 100))
            error = 1.645 * math.sqrt(1 / test + 1 / hold)
            inside += abs(math.log(test / (hold * 9) / 1.1)) <= error
        self.assertTrue(.86 < inside / 400 < .94, inside)
        out = run("lift-read", "--test-people", 900, "--test-buyers", 120, "--holdout-people", 900,
                  "--holdout-buyers", 100, "--spend", 1000, "--profit", 40).stdout
        self.assertIn("Caused by ads: 20 buyers", out)
        self.assertIn("range includes zero", out)
        self.assertIn("50.00 (range", out)
        self.assertIn("To break even: 25 extra buyers, a lift of 25%", out)

    def test_lift_plan_has_the_stated_power(self):
        out = run("lift-plan", "--weekly", 400, "--holdout", .5, "--lift", .1).stdout
        buyers = float(re.search(r"about ([\d,]+) buyers", out)[1].replace(",", ""))
        rng, seen = random.Random(9), 0
        for _ in range(2000):
            a, b = (rng.gauss(m, m ** .5) for m in (buyers * 1.1 / 2.1, buyers / 2.1))
            seen += math.log(a / b) > 1.645 * math.sqrt(1 / a + 1 / b)
        self.assertAlmostEqual(seen / 2000, .8, delta=.03)


class Checkers(unittest.TestCase):
    def script(self, path, *args):
        return subprocess.run([sys.executable, str(ROOT / "skills" / path), *args], capture_output=True, text=True).stdout

    def test_feed(self):
        head = "id,title,description,availability,condition,price,link,image_link,brand,item_group_id,sale_price\n"
        good = "A1,Shoe,Red shoe,in stock,new,20.00 USD,https://x.test/a,https://x.test/a.jpg,Acme,G1,\n"
        path = report(head + good + "A2,Shoe,Blue shoe,in stock,new,$20,https://x.test/b,https://x.test/b.jpg,,G1,\n"
                      "A3,Hat,Hat two,in stock,new,20.00 CAD,https://x.test/c,https://x.test/c.jpg,Acme,G2,25.00 CAD\n")
        out = self.script("meta-catalog-ads/scripts/check_feed.py", path, "--event-ids", report("A1\nG1\na3\nZ9\n"))
        for text in ("2 ids with a problem", "price is not written like 7.99 USD: 1 (A2)", "no brand, gtin or mpn", "sale_price is not below price: 1 (A3)",
                     "more than one currency", "Match rate on id: 25%", "1 of the 3 misses are group IDs", "1 of the misses differ only", "Z9"):
            self.assertIn(text, out)
        clean = self.script("meta-catalog-ads/scripts/check_feed.py", report(head + good))
        self.assertEqual(clean.count("- none"), 2)

    def test_copy(self):
        path = report("name,primary_text,headline,description\n"
                      "a,Are you diabetic? This cures diabetes.,Guaranteed results,Shop\n"
                      "b,A mattress that stays cool all night.,Sleep cooler,Free returns\n"
                      f"c,{'x' * 130},ok,ok\n")
        out = self.script("meta-ad-copy/scripts/check_copy.py", path)
        for text in ("something personal", "claims to cure", "needs proof", "130 characters", "b: primary_text 37, headline 12, description 12. No flags"):
            self.assertIn(text, out)


class Report(unittest.TestCase):
    HEAD = "Reporting starts,Reporting ends,Campaign name,Ad set name,Amount spent (USD),Results\n"

    def test_reads_export_and_skips_total(self):
        path = report(self.HEAD + '2026-11-01,2026-11-14,A,Broad,"1,200.00",120\n'
                      "2026-11-01,2026-11-14,A,Narrow,600,6\n2026-11-01,2026-11-14,,,1800,126\n")
        out = run("read", path, "--target", 20).stdout
        self.assertIn("2 rows at adset level over 14 days", out)
        self.assertIn("60.0 results a week, clearly under target", out)
        self.assertIn("3.0 results a week, under 50, clearly over target", out)
        self.assertIn("Total: spent 1800.00, 126 results", out)

    def test_different_results_are_kept_apart(self):
        out = run("read", ROOT / "examples/b2c/report.csv", "--target", 37.2).stdout
        self.assertIn("Traffic | Manual | Prospecting | US > Broad | LinkClick > Link clicks: spent 1500.00, 3900 results, cost 0.38", out)
        self.assertEqual(out.count("a different result"), 1)
        self.assertIn("Results are not added up", out)

    def test_bad_input_is_explained(self):
        for text in ("a,b\n1,2\n", "Campaign name,Amount spent,Results\nA,10,1\n", ""):
            out = run("read", report(text))
            self.assertNotEqual(out.returncode, 0)
            self.assertIn("Error:", out.stderr)


class Package(unittest.TestCase):
    def test_skills_are_complete(self):
        skills = sorted(ROOT.glob("skills/*/SKILL.md"))
        self.assertTrue(skills)
        for path in skills:
            text = path.read_text()
            self.assertTrue(text.startswith(f"---\nname: {path.parent.name}\n"), path)
            self.assertLessEqual(len(re.search(r"^description: (.*)$", text, re.M).group(1)), 1024)
            self.assertRegex(text, r'\ndescription: "[^"]+"\n', f"{path} needs a quoted description")
            if path.parent.name == "business-setup":
                continue
            for name in ("references/meta-facts.md", "scripts/meta_math.py"):
                self.assertEqual((path.parent / name).read_text(), (ROOT / "shared" / Path(name).name).read_text())

    def test_campaign_id_page(self):
        text = (ROOT / "shared/campaign-id.md").read_text(encoding="utf-8")
        for name in ("meta-conversion-tracking", "meta-naming"):
            self.assertEqual((ROOT / "skills" / name / "references/campaign-id.md").read_text(encoding="utf-8"), text, name)

    def test_form_tools_copy_and_sources(self):
        """The guide sits in the tracking skill, and its links are the tools' and platforms' own pages."""
        import re
        text = (ROOT / "shared/form-tools.md").read_text(encoding="utf-8")
        self.assertEqual((ROOT / "skills/meta-conversion-tracking/references/form-tools.md").read_text(encoding="utf-8"), text)
        own = ("google.com", "linkedin.com", "facebook.com", "hubspot.com", "typeform.com", "calendly.com",
               "contactform7.com", "wpforms.com", "wordpress.org", "adobe.com",
               "microsoft.com", "zapier.com")
        for host in re.findall(r"\]\(https://([^/)]+)", text):
            self.assertTrue(host.endswith(own), host)

    def test_gemini_and_copilot_zips(self):
        """Both apps want SKILL.md at the top level of the ZIP."""
        import zipfile
        root = Path(ROOT)
        for skill in root.glob("skills/*/SKILL.md"):
            self.assertLess(len(skill.read_text(encoding="utf-8")), 20000, skill)
            with zipfile.ZipFile(root / "downloads/gemini-copilot" / f"{skill.parent.name}.zip") as archive:
                self.assertEqual(archive.read("SKILL.md"), skill.read_bytes())

    def test_business_file(self):
        """Every skill reads the business file with the same words, and only the setup skill writes it."""
        lines = set()
        for path in ROOT.glob("skills/*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            if path.parent.name == "business-setup":
                self.assertEqual([p.name for p in path.parent.iterdir()], ["SKILL.md"])
                continue
            found = [line for line in text.split("\n") if "about-business.md" in line]
            self.assertEqual(len(found), 1, path)
            self.assertLess(text.index(found[0]), text.index("\n## "), path)
            lines.add(found[0])
        self.assertEqual(len(lines), 1)

    def test_downloads_and_samples_are_current(self):
        self.assertEqual(subprocess.run([sys.executable, str(ROOT / "build-zips.py"), "--check"]).returncode, 0)
        names = {p.parent.name for p in ROOT.glob("skills/*/SKILL.md")}
        readme = (ROOT / "README.md").read_text()
        for name in names:
            self.assertIn(f"skills/{name}/SKILL.md", readme)
            self.assertIn(f"downloads/{name}.zip", readme)

    def test_links_inside_the_repository_work(self):
        for path in (ROOT / "README.md", ROOT / "docs/connectors.md", ROOT / "examples/README.md"):
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", path.read_text()):
                self.assertTrue((path.parent / link).exists(), f"{path.name}: {link}")

    def test_house_style(self):
        for path in ROOT.rglob("*.md"):
            text = re.sub(r"```.*?```|`[^`]*`", "", path.read_text(), flags=re.S)
            self.assertNotRegex(text, "\u2014|\u2013| -- ", str(path))


if __name__ == "__main__":
    unittest.main()

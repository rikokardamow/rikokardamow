"""The stocks chart across the turn of the year: ISO week 53 and the first week of January.

The series is the cached CSV cut at 13 Nov 2026 plus synthetic prints, so the tests do not move
when real prints are appended. The expected values are worked by hand from the CSV (the
five-year averages) and from the plot geometry (x1 = 504 - 90.72 = 413.28, x0 = 43.2)."""

import csv
import re
import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402

CSV = HERE.parent / "data" / "wcestus1.csv"
SYNTHETIC = [
    ("2026-11-20", 418_906),
    ("2026-11-27", 418_000),
    ("2026-12-04", 418_000),
    ("2026-12-11", 418_000),
    ("2026-12-18", 418_000),
    ("2026-12-25", 420_000),
    ("2027-01-01", 410_000),
    ("2027-01-08", 405_000),
]


def series_to(day):
    with CSV.open() as f:
        rows = [(date.fromisoformat(r["period"]), int(r["thousand_barrels"])) for r in csv.DictReader(f)]
    rows = [r for r in rows if r[0] <= date(2026, 11, 13)]
    rows += [(date.fromisoformat(d), kb) for d, kb in SYNTHETIC]
    return [r for r in rows if r[0] <= date.fromisoformat(day)]


def render(day, theme="light"):
    series = series_to(day)
    weeks = build.by_week(series)
    s = build.stats(series, weeks)
    return s, weeks, build.chart(s, weeks, theme)


def parts(svg):
    """(circle (cx, cy), last point of the current-year path, (anchor, x, text) of the latest label)."""
    cx, cy = map(float, re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', svg).groups())
    d = re.search(r'<path d="(M[^"]+)" fill="none" stroke="#0F2A4A" stroke-width="1.2" stroke-linejoin', svg).group(1)
    last = tuple(map(float, d.split(" L")[-1].lstrip("M").split(",")))
    label = re.search(r'<text class="lab halo" x="([\d.]+)" y="[\d.]+" text-anchor="(\w+)" style="fill:#0F2A4A">([^<]+)<', svg)
    return (cx, cy), last, (label.group(2), float(label.group(1)), label.group(3))


class YearTurnTests(unittest.TestCase):
    def test_week_53_is_kept(self):
        weeks = build.by_week(series_to("2027-01-01"))
        self.assertEqual(weeks[2026][53], 410.0)
        self.assertIn(53, weeks[2020])  # 2020 has a week 53 in the cache too; it never enters a 2021-on span
        self.assertEqual(build.by_week.__doc__.split(".")[0], "{iso_year: {iso_week: mb}} for ISO weeks 1 to 53")

    def test_cut_at_1_jan_2027_is_week_53(self):
        s, _, svg = render("2027-01-01")
        self.assertEqual((s["year"], s["week"]), (2026, 53))
        self.assertEqual(s["date"], date(2027, 1, 1))
        self.assertAlmostEqual(s["value"], 410.0, places=4)
        # Week 53 is compared with week 52 of 2021 to 2025: 417.851 + 420.646 + 431.065 + 415.601 + 422.888
        self.assertAlmostEqual(s["avg"], 2108.051 / 5, places=4)
        self.assertAlmostEqual(s["avg"], 421.6102, places=4)
        self.assertAlmostEqual(s["last_year"], 422.888, places=4)
        circle, last, label = parts(svg)
        self.assertEqual(circle, (413.3, 207.6))
        self.assertEqual(circle, last)  # the dot is on the end of the line
        self.assertEqual(label, ("end", 410.3, "2026 · 410.0 mb"))

    def test_cut_at_25_dec_2026_is_week_52(self):
        s, _, svg = render("2026-12-25")
        self.assertEqual(s["week"], 52)
        circle, last, label = parts(svg)
        self.assertEqual(circle, (413.3, 190.8))
        self.assertEqual(circle, last)
        self.assertEqual(label[0], "end")

    def test_cut_at_8_jan_2027_is_week_1_of_2027(self):
        s, _, svg = render("2027-01-08")
        self.assertEqual((s["year"], s["week"]), (2027, 1))
        # Week 1 of 2022 to 2026: 2026's is the week ending Fri 2 Jan 2026
        self.assertAlmostEqual(s["avg"], 423.8012, places=4)
        self.assertAlmostEqual(s["last_year"], 419.056, places=4)
        circle, last, label = parts(svg)
        self.assertEqual(circle, (43.2, 205.9))
        self.assertEqual(circle, last)
        self.assertEqual(label, ("start", 46.2, "2027 · 405.0 mb"))
        # Week 1 minus the last week of the year before, 2022 to 2026: -4.553, 18.961, 1.338, -0.959, -3.832
        self.assertAlmostEqual(s["norm_change"], 10.955 / 5, places=4)
        self.assertEqual(build.table(s).splitlines()[4], "| 2022 to 2026 average change, same week | +2.2 |")

    def test_seasonal_change_in_a_week_53_build_uses_week_52(self):
        s, _, _ = render("2027-01-01")
        # Week 52 minus week 51, 2021 to 2025: -2.144, 1.694, -5.503, -1.178, -1.934; sum -9.065
        self.assertAlmostEqual(s["norm_change"], -9.065 / 5, places=4)
        self.assertEqual(build.table(s).splitlines()[4], "| 2021 to 2025 average change, same week | −1.8 |")

    def test_dot_is_on_the_line_in_dark_too(self):
        for day in ("2026-12-25", "2027-01-01", "2027-01-08"):
            _, _, svg = render(day, "dark")
            d = re.search(r'<path d="(M[^"]+)" fill="none" stroke="#9CC0F5" stroke-width="1.2" stroke-linejoin', svg).group(1)
            last = tuple(map(float, d.split(" L")[-1].lstrip("M").split(",")))
            cx, cy = map(float, re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', svg).groups())
            self.assertEqual((cx, cy), last, day)


if __name__ == "__main__":
    unittest.main()

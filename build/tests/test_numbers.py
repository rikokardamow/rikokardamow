"""Tests for the numbers the profile publishes: by_week, stats, signed, headline, where_in_range,
table and chart. Standard library only, no network. The tests read the cached CSV directly and
cut it at a fixed date, so later prints appended to the cache do not break them. Every expected
value is worked by hand from the CSV, not taken from the code's output."""

import csv
import hashlib
import sys
import unittest
import urllib.request
from datetime import date
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402

CSV = HERE.parent / "data" / "wcestus1.csv"


def no_network(*args, **kwargs):
    raise AssertionError("the tests must not touch the network")


def cut(day):
    """The cached series up to and including `day` (an ISO date), as load() returns it."""
    with CSV.open() as f:
        rows = [(date.fromisoformat(r["period"]), int(r["thousand_barrels"])) for r in csv.DictReader(f)]
    return [r for r in rows if r[0] <= date.fromisoformat(day)]


def built(day):
    series = cut(day)
    weeks = build.by_week(series)
    return series, weeks, build.stats(series, weeks)


class NumbersTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(urllib.request, "urlopen", no_network)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_cut_at_13_nov_2026(self):
        _, _, s = built("2026-11-13")
        self.assertEqual((s["year"], s["week"]), (2026, 46))
        self.assertEqual(s["date"], date(2026, 11, 13))
        self.assertAlmostEqual(s["value"], 417.797, places=4)
        self.assertAlmostEqual(s["change"], 3.380, places=4)  # 417.797 - 414.417
        self.assertAlmostEqual(s["last_year"], 424.155, places=4)
        # 2021 to 2025, ISO week 46: 434.020 + 431.665 + 448.054 + 430.292 + 424.155 = 2,168.186
        self.assertAlmostEqual(s["avg"], 2168.186 / 5, places=4)
        self.assertAlmostEqual(s["avg"], 433.6372, places=4)
        self.assertAlmostEqual(s["lo"], 424.155, places=4)
        self.assertAlmostEqual(s["hi"], 448.054, places=4)
        self.assertEqual((s["first"], s["last"]), (2021, 2025))

    def test_table_and_words_at_13_nov_2026(self):
        _, _, s = built("2026-11-13")
        self.assertEqual(
            build.table(s).splitlines()[2:],
            [
                "| Stocks, week ending 13 Nov 2026 | 417.8 |",
                "| Change on the week | +3.4 |",
                "| 2021 to 2025 average change, same week | +0.6 |",
                "| Same week of 2025 | 424.2 |",
                "| 2021 to 2025 average | 433.6 |",
                "| Gap to that average | −15.8 |",
                "| 2021 to 2025 range | 424.2 to 448.1 |",
            ],
        )
        self.assertEqual(build.headline(s), "US commercial crude stocks are 16 mb below the five-year average")
        self.assertEqual(build.where_in_range(s), "under the whole 2021 to 2025 range for the week")

    def test_cut_at_6_nov_2026(self):
        _, _, s = built("2026-11-06")
        self.assertEqual(s["week"], 45)
        self.assertAlmostEqual(s["change"], 4.657, places=4)  # 414.417 - 409.760, the waterfall's "built 4.7 mb"
        self.assertAlmostEqual(s["avg"], 433.008, places=3)
        # Week 45 minus week 44, 2021 to 2025: -2.101, -5.400, 3.592, 2.089, 6.413; sum 4.593
        self.assertAlmostEqual(s["norm_change"], 4.593 / 5, places=4)
        self.assertEqual(
            build.table(s).splitlines()[2:],
            [
                "| Stocks, week ending 6 Nov 2026 | 414.4 |",
                "| Change on the week | +4.7 |",
                "| 2021 to 2025 average change, same week | +0.9 |",
                "| Same week of 2025 | 427.6 |",
                "| 2021 to 2025 average | 433.0 |",
                "| Gap to that average | −18.6 |",
                "| 2021 to 2025 range | 427.6 to 439.4 |",
            ],
        )
        self.assertEqual(build.headline(s), "US commercial crude stocks are 19 mb below the five-year average")

    def test_seasonal_change_at_13_nov_2026(self):
        _, _, s = built("2026-11-13")
        # Week 46 minus week 45 in 2021 to 2025: 1.017, -3.690, 8.700, 0.545, -3.426; sum 3.146
        self.assertAlmostEqual(s["norm_change"], 3.146 / 5, places=4)
        self.assertAlmostEqual(s["norm_change"], 0.6292, places=4)
        rows = build.table(s).splitlines()[2:]
        self.assertEqual(rows[1], "| Change on the week | +3.4 |")
        self.assertEqual(rows[2], "| 2021 to 2025 average change, same week | +0.6 |")
        self.assertEqual(len(rows), 7)

    def test_seasonal_change_at_20_nov_2026(self):
        # The 20 Nov print, 418,906 kb, appended to the 13 Nov cut so the test does not depend on the cache tail.
        series = cut("2026-11-13") + [(date(2026, 11, 20), 418906)]
        weeks = build.by_week(series)
        s = build.stats(series, weeks)
        self.assertEqual(s["week"], 47)
        # Week 47 minus week 46: -0.909, -12.581, 1.610, -1.844, 2.774; sum -10.950
        self.assertAlmostEqual(s["norm_change"], -10.95 / 5, places=4)
        self.assertAlmostEqual(s["change"], 1.109, places=4)
        # Gap to the average: 418.906 - 2,157.236 / 5 (week 47: 433.111, 419.084, 449.664, 428.448, 426.929)
        self.assertAlmostEqual(s["avg"], 431.4472, places=4)
        rows = build.table(s).splitlines()[2:]
        self.assertEqual(
            rows,
            [
                "| Stocks, week ending 20 Nov 2026 | 418.9 |",
                "| Change on the week | +1.1 |",
                "| 2021 to 2025 average change, same week | \u22122.2 |",
                "| Same week of 2025 | 426.9 |",
                "| 2021 to 2025 average | 431.4 |",
                "| Gap to that average | \u221212.5 |",
                "| 2021 to 2025 range | 419.1 to 449.7 |",
            ],
        )

    def test_seasonal_change_missing_year_is_n_a(self):
        s = {
            "date": date(2026, 11, 13), "year": 2026, "value": 417.8, "change": 3.4, "last_year": 424.2,
            "avg": 433.6, "lo": 424.2, "hi": 448.1, "first": 2021, "last": 2025, "norm_change": None,
        }
        self.assertIn("| 2021 to 2025 average change, same week | n/a |", build.table(s))

    def test_signed(self):
        self.assertEqual(build.signed(0.04), "0.0")
        self.assertEqual(build.signed(-0.04), "0.0")
        self.assertEqual(build.signed(3.38), "+3.4")
        self.assertEqual(build.signed(-15.8372), "−15.8")

    def test_headline_thresholds(self):
        s = {"avg": 430.0, "value": 428.6}  # 1.4 below: in line
        self.assertEqual(build.headline(s), "US commercial crude stocks are in line with the five-year average")
        s = {"avg": 430.0, "value": 428.4}  # 1.6 below: rounds to 2
        self.assertEqual(build.headline(s), "US commercial crude stocks are 2 mb below the five-year average")
        s = {"avg": 430.0, "value": 432.0}
        self.assertEqual(build.headline(s), "US commercial crude stocks are 2 mb above the five-year average")

    def test_where_in_range(self):
        s = {"lo": 424.0, "hi": 448.0, "first": 2021, "last": 2025}
        self.assertEqual(build.where_in_range({**s, "value": 424.0}), "inside the 2021 to 2025 range for the week")
        self.assertEqual(build.where_in_range({**s, "value": 448.0}), "inside the 2021 to 2025 range for the week")
        self.assertEqual(build.where_in_range({**s, "value": 423.9}), "under the whole 2021 to 2025 range for the week")
        self.assertEqual(build.where_in_range({**s, "value": 448.1}), "over the whole 2021 to 2025 range for the week")

    def test_golden_svgs_at_13_nov_2026(self):
        _, weeks, s = built("2026-11-13")
        sha = {theme: hashlib.sha256(build.chart(s, weeks, theme).encode()).hexdigest() for theme in build.THEMES}
        self.assertEqual(sha["light"], "90e9444179aec32d96617621a31041aeebfb0eec1dd8b5dbdb428780881a44b0")
        self.assertEqual(sha["dark"], "0644a2678394e2f650ec107d039c9880b2fc960d411bced9b310eb736ba35d96")


if __name__ == "__main__":
    unittest.main()

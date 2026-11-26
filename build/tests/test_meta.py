"""The data vintage: load() with a key records when the series was retrieved in
build/data/wcestus1.meta.json, and the caption's "as of" clause reads it. Without a matching meta
file the caption states the week and no time at all, so a release time is never invented.
`fetch` and the clock are mocked, and build.CACHE is a temp copy, so nothing real is touched."""

import csv
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import ExitStack
from datetime import date, datetime, timezone
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402

COMMITTED = HERE.parent / "data" / "wcestus1.csv"
NOW = datetime(2026, 11, 26, 14, 5, 41, tzinfo=timezone.utc)


def base_rows():
    with COMMITTED.open() as f:
        rows = [(date.fromisoformat(r["period"]), int(r["thousand_barrels"])) for r in csv.DictReader(f)]
    return [r for r in rows if r[0] <= date(2026, 11, 13)]


class MetaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.cache = self.dir / "wcestus1.csv"
        self.meta = self.dir / "wcestus1.meta.json"
        self.base = base_rows()
        with self.cache.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["period", "thousand_barrels"])
            w.writerows((d.isoformat(), v) for d, v in self.base)
        self.fetched = self.base + [(date(2026, 11, 20), 418906)]

    def keyed_load(self, fetched):
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(build, "CACHE", self.cache))
            stack.enter_context(mock.patch.object(build, "fetch", return_value=fetched))
            stack.enter_context(mock.patch.object(build, "utc_now", return_value=NOW))
            stack.enter_context(mock.patch.dict(os.environ, {"EIA_API_KEY": "secret-key"}))
            return build.load()

    def stats_at_20_nov(self):
        weeks = build.by_week(self.fetched)
        return build.stats(self.fetched, weeks)

    def caption(self, s):
        with mock.patch.object(build, "CACHE", self.cache):
            return build.caption(s)

    def test_keyed_load_writes_the_meta_file(self):
        self.keyed_load(self.fetched)
        text = self.meta.read_text()
        self.assertEqual(
            json.loads(text),
            {"last_period": "2026-11-20", "retrieved_utc": "2026-11-26T14:05Z", "rows": 2304, "series": "WCESTUS1"},
        )
        keys = re.findall(r'"(\w+)":', text)
        self.assertEqual(keys, sorted(keys))  # sorted keys, so reruns are byte-identical
        self.assertTrue(text.endswith("\n"))

    def test_caption_with_matching_meta_names_the_retrieval_time(self):
        self.keyed_load(self.fetched)
        cap = self.caption(self.stats_at_20_nov())
        self.assertTrue(
            cap.endswith(
                "Source: U.S. EIA, Weekly Petroleum Status Report, Table 4 (WCESTUS1); public domain; "
                "week ending 20 Nov 2026, as retrieved 2026-11-26 14:05 UTC.*"
            ),
            cap,
        )
        self.assertRegex(cap, r"as retrieved \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC\.\*$")
        self.assertNotIn("as of", cap)

    def test_caption_without_meta_has_no_time(self):
        cap = self.caption(self.stats_at_20_nov())
        self.assertTrue(cap.endswith("Table 4 (WCESTUS1); public domain; week ending 20 Nov 2026.*"), cap)
        self.assertNotIn("retrieved", cap)

    def test_caption_with_a_meta_for_another_week_has_no_time(self):
        self.keyed_load(self.base)  # meta says last_period 2026-11-13
        cap = self.caption(self.stats_at_20_nov())
        self.assertTrue(cap.endswith("public domain; week ending 20 Nov 2026.*"), cap)

    def test_caption_with_a_broken_meta_file_has_no_time(self):
        self.meta.write_text("{not json")
        cap = self.caption(self.stats_at_20_nov())
        self.assertTrue(cap.endswith("public domain; week ending 20 Nov 2026.*"), cap)

    def test_keyless_load_never_touches_the_meta_file(self):
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(build, "CACHE", self.cache))
            stack.enter_context(mock.patch.dict(os.environ, {}, clear=False))
            os.environ.pop("EIA_API_KEY", None)
            build.load()
        self.assertFalse(self.meta.exists())
        self.meta.write_text('{"keep": "me"}\n')
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(build, "CACHE", self.cache))
            stack.enter_context(mock.patch.dict(os.environ, {}, clear=False))
            os.environ.pop("EIA_API_KEY", None)
            build.load()
        self.assertEqual(self.meta.read_text(), '{"keep": "me"}\n')

    def test_a_refused_reply_writes_no_meta_file(self):
        with self.assertRaises(SystemExit):
            self.keyed_load([])
        self.assertFalse(self.meta.exists())


if __name__ == "__main__":
    unittest.main()

"""load() with a key must never shrink or damage the cache. `fetch` is mocked; build.CACHE is a
temp copy of the committed cache cut at 13 Nov 2026 (2,303 weekly rows), so no real file is touched."""

import csv
import hashlib
import io
import os
import sys
import tempfile
import unittest
from contextlib import ExitStack, redirect_stdout
from datetime import date
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402

COMMITTED = HERE.parent / "data" / "wcestus1.csv"


def base_rows():
    with COMMITTED.open() as f:
        rows = [(date.fromisoformat(r["period"]), int(r["thousand_barrels"])) for r in csv.DictReader(f)]
    return [r for r in rows if r[0] <= date(2026, 11, 13)]


class LoadTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.cache = self.dir / "wcestus1.csv"
        self.base = base_rows()
        with self.cache.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["period", "thousand_barrels"])
            w.writerows((d.isoformat(), v) for d, v in self.base)
        self.before = self.sha()

    def sha(self):
        return hashlib.sha256(self.cache.read_bytes()).hexdigest()

    def run_load(self, fetched):
        out = io.StringIO()
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(build, "CACHE", self.cache))
            stack.enter_context(mock.patch.object(build, "fetch", return_value=fetched))
            stack.enter_context(mock.patch.dict(os.environ, {"EIA_API_KEY": "secret-key"}))
            stack.enter_context(redirect_stdout(out))
            try:
                result = build.load()
            except SystemExit as exit_:
                return None, out.getvalue(), str(exit_.code)
        return result, out.getvalue(), None

    def assertNoTmp(self):
        self.assertEqual(sorted(p.name for p in self.dir.iterdir() if p.suffix != ".json"), ["wcestus1.csv"])

    def test_empty_reply_keeps_the_cache(self):
        result, out, exit_msg = self.run_load([])
        self.assertIsNone(result)
        self.assertEqual(
            exit_msg,
            "EIA returned 0 rows to none; the cache has 2303 to 2026-11-13. Cache kept, nothing written. "
            "If the EIA really restated the series, delete build/data/wcestus1.csv and rebuild.",
        )
        self.assertNotIn("secret-key", exit_msg)
        self.assertEqual(self.sha(), self.before)
        self.assertNoTmp()

    def test_reply_missing_the_last_row_keeps_the_cache(self):
        result, _, exit_msg = self.run_load(self.base[:-1])
        self.assertIsNone(result)
        self.assertTrue(exit_msg.startswith("EIA returned 2302 rows to 2026-11-06; the cache has 2303 to 2026-11-13."))
        self.assertEqual(self.sha(), self.before)
        self.assertNoTmp()

    def test_same_length_but_older_end_keeps_the_cache(self):
        shifted = self.base[:-1] + [(date(2026, 11, 6), 1)]
        result, _, exit_msg = self.run_load(shifted)
        self.assertIsNone(result)
        self.assertIn("Cache kept", exit_msg)
        self.assertEqual(self.sha(), self.before)

    def test_a_new_week_is_written_without_a_revision_note(self):
        fetched = self.base + [(date(2026, 11, 20), 418906)]
        result, out, exit_msg = self.run_load(fetched)
        self.assertIsNone(exit_msg)
        self.assertEqual(len(result), 2304)
        self.assertEqual(self.cache.read_text().splitlines()[-1], "2026-11-20,418906")
        self.assertEqual(len(self.cache.read_text().splitlines()), 2305)
        self.assertNotIn("differ", out)
        self.assertNoTmp()

    def test_a_revised_past_value_is_reported_and_written(self):
        fetched = list(self.base)
        fetched[-10] = (fetched[-10][0], fetched[-10][1] + 1)
        fetched.append((date(2026, 11, 20), 418906))
        _, out, exit_msg = self.run_load(fetched)
        self.assertIsNone(exit_msg)
        self.assertIn("1 earlier week differs from the cache (revised by the EIA)", out)
        self.assertEqual(self.cache.read_text().splitlines()[-1], "2026-11-20,418906")
        self.assertIn(f"{fetched[-11][0].isoformat()},{fetched[-11][1]}", self.cache.read_text())
        self.assertNoTmp()

    def test_two_revisions_use_the_plural(self):
        fetched = [(d, v + 1) if i in (5, 6) else (d, v) for i, (d, v) in enumerate(self.base)]
        _, out, _ = self.run_load(fetched + [(date(2026, 11, 20), 418906)])
        self.assertIn("2 earlier weeks differ from the cache (revised by the EIA)", out)

    def test_no_cache_yet_writes_a_fresh_one(self):
        self.cache.unlink()
        result, _, exit_msg = self.run_load(self.base)
        self.assertIsNone(exit_msg)
        self.assertEqual(len(result), 2303)
        self.assertEqual(self.cache.read_text().splitlines()[0], "period,thousand_barrels")
        self.assertNoTmp()

    def test_keyless_load_reads_the_cache_and_writes_nothing(self):
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(build, "CACHE", self.cache))
            stack.enter_context(mock.patch.dict(os.environ, {}, clear=False))
            os.environ.pop("EIA_API_KEY", None)
            stack.enter_context(mock.patch.object(build, "fetch", side_effect=AssertionError("no fetch without a key")))
            result = build.load()
        self.assertEqual(result, self.base)
        self.assertEqual(self.sha(), self.before)


if __name__ == "__main__":
    unittest.main()

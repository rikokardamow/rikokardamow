"""Tests for `build.py --check`. No network: the EIA call is replaced by a recorded fixture."""

import io
import json
import os
import sys
import urllib.request
from contextlib import ExitStack, redirect_stdout
from pathlib import Path
from unittest import mock
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402

FIXTURE = json.loads((HERE / "fixtures" / "eia_latest.json").read_text())  # EIA's newest week: 2026-11-13


def no_network(*args, **kwargs):
    raise AssertionError("the tests must not touch the network")


def readme(week):
    return f"intro\n<!-- built -->\n<sub>Stocks chart ... last built for the week ending {week}. Other.</sub>\n<!-- /built -->\n"


class CheckTests(unittest.TestCase):
    def run_check(self, built, key="test-key", fixture=FIXTURE):
        out = io.StringIO()
        env = {"EIA_API_KEY": key} if key else {}
        with ExitStack() as stack:
            call = stack.enter_context(mock.patch.object(build, "_open_json", return_value=fixture))
            stack.enter_context(mock.patch.object(urllib.request, "urlopen", no_network))
            stack.enter_context(mock.patch.dict("os.environ", env))
            if not key:
                os.environ.pop("EIA_API_KEY", None)
            stack.enter_context(mock.patch.object(build, "README", mock.Mock(read_text=lambda: readme(built))))
            stack.enter_context(mock.patch.object(build, "load", no_network))
            stack.enter_context(mock.patch.object(build, "chart", no_network))
            stack.enter_context(redirect_stdout(out))
            code = build.check()
        return code, out.getvalue(), call

    def test_newer_week_exits_1(self):
        code, out, call = self.run_check("6 Nov 2026")
        self.assertEqual(code, 1)
        self.assertEqual(out.strip(), "README is built for the week ending 6 Nov 2026; EIA has 13 Nov 2026. Run build/build.py.")
        self.assertEqual(call.call_count, 1)

    def test_same_week_exits_0(self):
        code, out, _ = self.run_check("13 Nov 2026")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "current: week ending 13 Nov 2026")

    def test_no_key_exits_2_without_a_call(self):
        code, out, call = self.run_check("6 Nov 2026", key="")
        self.assertEqual(code, 2)
        self.assertEqual(
            out.strip(), "no EIA_API_KEY: cannot check the EIA; README is built for the week ending 6 Nov 2026"
        )
        call.assert_not_called()

    def test_eia_failure_exits_2_and_does_not_print_the_error(self):
        out = io.StringIO()
        with ExitStack() as stack:
            stack.enter_context(mock.patch.dict("os.environ", {"EIA_API_KEY": "secret-key"}))
            stack.enter_context(mock.patch.object(build, "README", mock.Mock(read_text=lambda: readme("6 Nov 2026"))))
            stack.enter_context(mock.patch.object(build, "_open_json", side_effect=OSError("api_key=secret-key")))
            stack.enter_context(redirect_stdout(out))
            code = build.check()
        self.assertEqual(code, 2)
        self.assertNotIn("secret-key", out.getvalue())

    def test_query_asks_for_one_newest_row(self):
        _, _, call = self.run_check("13 Nov 2026")
        url = call.call_args[0][0]
        self.assertIn("sort%5B0%5D%5Bdirection%5D=desc", url)
        self.assertIn("length=1", url)

    def test_parse_date(self):
        self.assertEqual(build.built_week(readme("6 Nov 2026")).isoformat(), "2026-11-06")

    def test_main_flag_writes_nothing(self):
        with ExitStack() as stack:
            stack.enter_context(mock.patch.object(sys, "argv", ["build.py", "--check"]))
            stack.enter_context(mock.patch.object(build, "check", return_value=1))
            stack.enter_context(mock.patch.object(build, "load", no_network))
            ctx = stack.enter_context(self.assertRaises(SystemExit))
            build.main()
        self.assertEqual(ctx.exception.code, 1)


if __name__ == "__main__":
    unittest.main()

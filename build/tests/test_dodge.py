"""dodge() runs on the oldest supported Python (3.9): no itertools.pairwise."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build  # noqa: E402


class DodgeTests(unittest.TestCase):
    def test_close_labels_are_pushed_apart(self):
        labs = [{"y": 100.0}, {"y": 102.0}, {"y": 103.0}]
        out = build.dodge(labs, gap=9, top=0, bottom=500)
        self.assertEqual([lab["y"] for lab in out], [100.0, 109.0, 118.0])

    def test_overflow_at_the_bottom_shifts_all_up(self):
        labs = [{"y": 95.0}, {"y": 98.0}]
        out = build.dodge(labs, gap=9, top=0, bottom=100)
        self.assertEqual([lab["y"] for lab in out], [95.0 - 4.0, 104.0 - 4.0])


if __name__ == "__main__":
    unittest.main()

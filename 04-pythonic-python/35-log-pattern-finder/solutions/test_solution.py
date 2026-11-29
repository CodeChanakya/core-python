import unittest
from datetime import datetime

from solution import bursts, find_emails, parse_duration


class SolutionTest(unittest.TestCase):
    def test_emails(self):
        text = "Write to a.b@x.org, or c@d.co.uk. Not this: @home or user@."
        self.assertEqual(find_emails(text), ["a.b@x.org", "c@d.co.uk"])
        self.assertEqual(find_emails("nothing"), [])

    def test_durations(self):
        self.assertEqual(parse_duration("1h 30m 15s"), 5415)
        self.assertEqual(parse_duration("45s"), 45)
        self.assertEqual(parse_duration("2h"), 7200)
        self.assertEqual(parse_duration("5m 1s"), 301)
        self.assertEqual(parse_duration("1h15s"), 3615)

    def test_bad_durations(self):
        for bad in ["", "   ", "soon", "5 minutes", "1d"]:
            with self.assertRaises(ValueError):
                parse_duration(bad)

    def test_bursts(self):
        t = lambda s: datetime(2026, 3, 2, 10, 0, s)
        groups = bursts([t(0), t(5), t(9), t(40), t(41)], 10)
        self.assertEqual(groups, [[t(0), t(5), t(9)], [t(40), t(41)]])

    def test_bursts_edge_cases(self):
        t = lambda s: datetime(2026, 3, 2, 10, 0, s)
        self.assertEqual(bursts([], 10), [])
        self.assertEqual(bursts([t(1)], 10), [[t(1)]])
        self.assertEqual(bursts([t(0), t(10)], 10), [[t(0), t(10)]])
        self.assertEqual(bursts([t(0), t(11)], 10), [[t(0)], [t(11)]])


if __name__ == "__main__":
    unittest.main()

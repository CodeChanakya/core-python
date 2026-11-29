import inspect
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from logfinder import patterns, reader, report
from logfinder.entries import Level, LogEntry, parse_line

LOG = """\
2026-03-02 09:00:05 INFO [auth] Login ok user=alice ip=10.0.0.7
2026-03-02 09:01:12 WARNING [auth] Login failed user=bob ip=10.0.0.9 attempts=2
2026-03-02 09:01:40 ERROR [payments] Card declined user=alice id=4821 ip=10.0.0.7
broken line

2026-03-02 09:17:30 ERROR [db] Timeout after 30s
2026-03-02 09:17:31 ERROR [db] Timeout after 30s
2026-03-02 10:02:44 WARNING [auth] Login failed user=bob ip=10.0.0.9 attempts=3
2026-03-02 10:02:50 CRITICAL [auth] Account locked user=bob contact=bob@example.com
2026-13-02 10:05:00 INFO [app] month thirteen
2026-03-02 10:06:00 debug [app] lower case
"""


class LogCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "app.log"
        self.path.write_text(LOG, encoding="utf-8")

    def entries(self):
        return reader.read_entries(self.path)


class PatternsTest(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(patterns.find_pairs("a=1 b=two c"), {"a": "1", "b": "two"})
        self.assertEqual(patterns.find_pairs("nothing here"), {})

    def test_ip_shape_and_range(self):
        self.assertTrue(patterns.valid_ip("255.255.255.255"))
        self.assertTrue(patterns.valid_ip("0.0.0.0"))
        for bad in ["256.1.1.1", "1.2.3", "1.2.3.4.5", "a.b.c.d", ""]:
            self.assertFalse(patterns.valid_ip(bad), bad)

    def test_find_ips_drops_impossible_ones(self):
        self.assertEqual(patterns.find_ips("10.0.0.1 and 999.1.1.1 and 8.8.8.8"), ["10.0.0.1", "8.8.8.8"])

    def test_durations(self):
        self.assertEqual(patterns.find_durations("wait 30s or 250ms or 5m"), [(30, "s"), (250, "ms"), (5, "m")])
        self.assertEqual(patterns.find_durations("version 2.4.1"), [])

    def test_mask_emails(self):
        self.assertEqual(patterns.mask_emails("mail a.b@x.org now"), "mail a***@x.org now")
        self.assertEqual(patterns.mask_emails("a@b.co and c@d.io"), "a***@b.co and c***@d.io")
        self.assertEqual(patterns.mask_emails("no address"), "no address")

    def test_split_items(self):
        self.assertEqual(patterns.split_items("a, b;c,;  d"), ["a", "b", "c", "d"])
        self.assertEqual(patterns.split_items(""), [])

    def test_greedy_and_lazy(self):
        self.assertEqual(patterns.first_tag("<b>x</b>", lazy=False), "<b>x</b>")
        self.assertEqual(patterns.first_tag("<b>x</b>", lazy=True), "<b>")
        self.assertIsNone(patterns.first_tag("no tags", lazy=True))

    def test_literal_escapes_symbols(self):
        self.assertIsNotNone(patterns.literal("0.93").search("ratio 0.93"))
        self.assertIsNone(patterns.literal("0.93").search("ratio 0x93"))
        self.assertIsNotNone(patterns.compiled("0.93").search("ratio 0x93"))

    def test_compiled_is_cached(self):
        patterns.compiled.cache_clear()
        first = patterns.compiled(r"\d+")
        second = patterns.compiled(r"\d+")
        self.assertIs(first, second)
        self.assertEqual(patterns.compiled.cache_info().hits, 1)

    def test_compiled_ignore_case(self):
        self.assertIsNotNone(patterns.compiled("abc", True).search("xABCx"))
        self.assertIsNone(patterns.compiled("abc", False).search("xABCx"))

    def test_line_groups(self):
        groups = patterns.LINE.match("2026-03-02 09:01:40 ERROR [payments] hi there  ").groupdict()
        self.assertEqual(groups, {"when": "2026-03-02 09:01:40", "level": "ERROR", "module": "payments", "message": "hi there"})


class ParseTest(unittest.TestCase):
    def test_good_line(self):
        entry = parse_line("2026-03-02 09:01:40 ERROR [payments] Card declined user=alice")
        self.assertEqual(entry.when, datetime(2026, 3, 2, 9, 1, 40))
        self.assertIs(entry.level, Level.ERROR)
        self.assertEqual((entry.module, entry.fields), ("payments", {"user": "alice"}))

    def test_damaged_lines(self):
        for line in ["", "garbage", "2026-03-02 ERROR [x] no time", "2026-13-02 10:00:00 INFO [x] month 13",
                     "2026-03-02 10:00:00 info [x] lower", "2026-03-02 10:00:00 INFO app no brackets",
                     "2026-02-30 10:00:00 INFO [x] no such day"]:
            self.assertIsNone(parse_line(line), line)

    def test_levels_compare_like_numbers(self):
        self.assertTrue(Level.ERROR > Level.WARNING)
        self.assertEqual(sorted([Level.INFO, Level.CRITICAL, Level.DEBUG])[0], Level.DEBUG)
        self.assertEqual(Level["WARNING"], 30)

    def test_entry_is_frozen_and_ignores_fields_in_equality(self):
        a = LogEntry(datetime(2026, 1, 1), Level.INFO, "m", "x", {"a": "1"})
        b = LogEntry(datetime(2026, 1, 1), Level.INFO, "m", "x", {"b": "2"})
        self.assertEqual(a, b)
        with self.assertRaises(Exception):
            a.module = "other"


class ReaderTest(LogCase):
    def test_reads_good_lines_and_reports_bad_ones(self):
        bad = []
        entries = list(reader.read_entries(self.path, bad))
        self.assertEqual(len(entries), 7)
        self.assertEqual(bad, [4, 10, 11])

    def test_is_lazy(self):
        bad = []
        stream = reader.read_entries(self.path, bad)
        self.assertTrue(inspect.isgenerator(stream))
        self.assertEqual(bad, [])
        next(stream)
        self.assertEqual(bad, [])
        list(stream)
        self.assertEqual(bad, [4, 10, 11])

    def test_works_without_a_bad_list(self):
        self.assertEqual(len(list(self.entries())), 7)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            list(reader.read_entries(self.path.with_name("nope.log")))

    def test_at_least(self):
        self.assertEqual(len(list(reader.at_least(self.entries(), Level.ERROR))), 4)
        self.assertEqual(len(list(reader.at_least(self.entries(), Level.CRITICAL))), 1)
        self.assertEqual(len(list(reader.at_least(self.entries(), Level.DEBUG))), 7)

    def test_in_modules(self):
        self.assertEqual(len(list(reader.in_modules(self.entries(), "db"))), 2)
        self.assertEqual(len(list(reader.in_modules(self.entries(), "db", "payments"))), 3)
        self.assertEqual(list(reader.in_modules(self.entries(), "nothing")), [])

    def test_between_includes_start_but_not_end(self):
        got = list(reader.between(self.entries(), datetime(2026, 3, 2, 9, 1, 12), datetime(2026, 3, 2, 9, 17, 30)))
        self.assertEqual([e.level.name for e in got], ["WARNING", "ERROR"])

    def test_matching_and_containing(self):
        self.assertEqual(len(list(reader.matching(self.entries(), r"Login failed user=\w+"))), 2)
        self.assertEqual(len(list(reader.matching(self.entries(), r"login", ignore_case=True))), 3)
        self.assertEqual(len(list(reader.matching(self.entries(), r"login"))), 0)
        self.assertEqual(len(list(reader.containing(self.entries(), "after 30s"))), 2)

    def test_filters_chain(self):
        chain = reader.in_modules(reader.at_least(self.entries(), Level.WARNING), "auth")
        self.assertEqual([e.level.name for e in chain], ["WARNING", "WARNING", "CRITICAL"])


class ReportTest(LogCase):
    def test_summary(self):
        s = report.summarize(self.entries())
        self.assertEqual(s.total, 7)
        self.assertEqual(s.by_level[Level.ERROR], 3)
        self.assertEqual(s.by_module["auth"], 4)
        self.assertEqual((s.first, s.last), (datetime(2026, 3, 2, 9, 0, 5), datetime(2026, 3, 2, 10, 2, 50)))
        self.assertEqual(len(s.errors), 4)

    def test_summary_of_nothing(self):
        s = report.summarize(iter([]))
        self.assertEqual((s.total, s.first, s.errors), (0, None, []))
        self.assertIn("nothing", report.format_summary(s))

    def test_top_breaks_ties_alphabetically(self):
        from collections import Counter
        self.assertEqual(report.top(Counter("bbaacc"), 2), [("a", 2), ("b", 2)])

    def test_failed_logins_and_ips(self):
        self.assertEqual(report.failed_logins(self.entries()), {"bob": 2})
        self.assertEqual(report.top(report.ip_activity(self.entries())), [("10.0.0.7", 2), ("10.0.0.9", 2)])

    def test_busiest_hours(self):
        self.assertEqual(report.busiest_hours(self.entries()), [(9, 5), (10, 2)])

    def test_repeated_messages(self):
        self.assertEqual(report.repeated_messages(self.entries()), [("db", "Timeout after 30s", 2)])

    def test_format_masks_emails(self):
        text = report.format_summary(report.summarize(self.entries()))
        self.assertIn("b***@example.com", text)
        self.assertNotIn("bob@example.com", text)
        self.assertIn("Levels  : CRITICAL 1, ERROR 3, WARNING 2, INFO 1", text)


if __name__ == "__main__":
    unittest.main()

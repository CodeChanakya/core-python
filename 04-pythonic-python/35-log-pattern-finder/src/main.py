"""Runs the whole project on a fixed log written to a temporary folder."""
import tempfile
from datetime import datetime
from pathlib import Path

from logfinder import patterns, reader, report
from logfinder.entries import Level, parse_line

LOG = """\
2026-03-02 09:00:01 INFO [app] Service started version=2.4.1
2026-03-02 09:00:05 INFO [auth] Login ok user=alice ip=10.0.0.7
2026-03-02 09:01:12 WARNING [auth] Login failed user=bob ip=10.0.0.9 attempts=2
2026-03-02 09:01:40 ERROR [payments] Card declined user=alice id=4821 ip=10.0.0.7
this line is damaged and has no timestamp

2026-03-02 09:15:07 INFO [payments] Payment ok user=carol id=4822 amount=19.99
2026-03-02 09:17:30 ERROR [db] Timeout after 30s host=db1.internal
2026-03-02 09:17:31 ERROR [db] Timeout after 30s host=db1.internal
2026-03-02 09:30:00 DEBUG [cache] Hit ratio 0.93
2026-03-02 10:02:44 WARNING [auth] Login failed user=bob ip=10.0.0.9 attempts=3
2026-03-02 10:02:50 CRITICAL [auth] Account locked user=bob ip=10.0.0.9 contact=bob@example.com
2026-03-02 10:05:00 INFO [app] Health check ok
2026-03-02 10:20:13 ERROR [payments] Card declined user=dave id=4830 ip=192.168.1.20
2026-03-32 10:21:00 INFO [app] Impossible date
2026-03-02 11:00:00 info [app] Lower-case level
2026-03-02 11:00:05 INFO [app] Service stopped
"""


def main():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "app.log"
        path.write_text(LOG, encoding="utf-8")

        print("1. Parsing one line")
        entry = parse_line("2026-03-02 09:01:40 ERROR [payments] Card declined user=alice id=4821")
        print("  ", entry.level.name, entry.module, "|", entry.message)
        print("   fields:", entry.fields)
        print("   regex groups:", patterns.LINE.match("2026-03-02 09:01:40 ERROR [payments] hi").groupdict())
        print()

        print("2. Reading lazily")
        bad = []
        stream = reader.read_entries(path, bad)
        print("   before reading anything, damaged lines found:", bad)
        first = next(stream)
        print("   first entry:", first.module, "|", first.message)
        rest = list(stream)
        print("   entries read:", 1 + len(rest), "| damaged line numbers:", bad)
        print("   (the three damaged lines: no timestamp, month 32, lower-case level)")
        print()

        print("3. The summary")
        print(report.format_summary(report.summarize(reader.read_entries(path))))
        print()

        print("4. Filtering with chained generators")
        warnings = reader.at_least(reader.read_entries(path), Level.WARNING)
        auth = reader.in_modules(warnings, "auth")
        print("   warnings or worse in auth:", [(e.when.strftime("%H:%M:%S"), e.level.name) for e in auth])
        window = reader.between(reader.read_entries(path), datetime(2026, 3, 2, 9, 15), datetime(2026, 3, 2, 9, 31))
        print("   between 09:15 and 09:31 :", [e.message[:20] for e in window])
        print()

        print("5. Searching by pattern")
        patterns.compiled.cache_clear()
        declined = list(reader.matching(reader.read_entries(path), r"declined user=(\w+)"))
        print("   'declined user=...' :", [e.fields["user"] for e in declined])
        again = list(reader.matching(reader.read_entries(path), r"declined user=(\w+)"))
        print("   same pattern again  :", len(again), "found; cache hits:", patterns.compiled.cache_info().hits)
        print("   ignoring case       :", len(list(reader.matching(reader.read_entries(path), r"TIMEOUT", ignore_case=True))))
        print("   exact text 'ratio 0.93':", len(list(reader.containing(reader.read_entries(path), "ratio 0.93"))))
        print("   the pattern 'ratio 0.93' also matches 'ratio 0x93':", bool(patterns.compiled(r"ratio 0.93").search("ratio 0x93")))
        print()

        print("6. Counting")
        print("   failed logins :", report.top(report.failed_logins(reader.read_entries(path))))
        print("   busiest hours :", report.busiest_hours(reader.read_entries(path)))
        print("   ip addresses  :", report.top(report.ip_activity(reader.read_entries(path))))
        print("   repeated lines:", report.repeated_messages(reader.read_entries(path)))
        print()

        print("7. Small pattern tools")
        print("   find_durations:", patterns.find_durations("Timeout after 30s, then 250ms, then 5m"))
        print("   valid_ip      :", {ip: patterns.valid_ip(ip) for ip in ["10.0.0.7", "300.1.1.1", "1.2.3"]})
        print("   find_ips      :", patterns.find_ips("from 10.0.0.7 via 999.9.9.9 to 192.168.1.20"))
        print("   mask_emails   :", patterns.mask_emails("write to alice@example.com or bob.smith@mail.co.uk"))
        print("   split_items   :", patterns.split_items("red, green;blue,  pink"))
        print("   greedy vs lazy:", patterns.first_tag("<b>bold</b>", lazy=False), "vs", patterns.first_tag("<b>bold</b>", lazy=True))


if __name__ == "__main__":
    main()

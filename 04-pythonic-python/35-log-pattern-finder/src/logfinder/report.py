"""Counting, grouping and printing."""
import itertools
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime

from .entries import Level
from .patterns import find_ips, mask_emails


@dataclass
class Summary:
    total: int = 0
    by_level: Counter = field(default_factory=Counter)
    by_module: Counter = field(default_factory=Counter)
    first: datetime | None = None
    last: datetime | None = None
    errors: list = field(default_factory=list)


def summarize(entries):
    """One pass over the entries. Works on a generator, which can only be read once."""
    summary = Summary()
    for entry in entries:
        summary.total += 1
        summary.by_level[entry.level] += 1
        summary.by_module[entry.module] += 1
        summary.first = entry.when if summary.first is None else min(summary.first, entry.when)
        summary.last = entry.when if summary.last is None else max(summary.last, entry.when)
        if entry.level >= Level.ERROR:
            summary.errors.append(entry)
    return summary


def top(counter, n=3):
    """The n biggest counts, with ties in alphabetical (or numeric) order so the answer never varies."""
    return sorted(counter.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def busiest_hours(entries, n=2):
    return top(Counter(e.when.hour for e in entries), n)


def failed_logins(entries):
    return Counter(e.fields["user"] for e in entries
                   if e.message.startswith("Login failed") and "user" in e.fields)


def ip_activity(entries):
    return Counter(ip for e in entries for ip in find_ips(e.message))


def repeated_messages(entries):
    """Neighbouring entries with the same module and message are counted together."""
    groups = itertools.groupby(entries, key=lambda e: (e.module, e.message))
    counted = [(module, message, len(list(group))) for (module, message), group in groups]
    return [item for item in counted if item[2] > 1]


def format_summary(summary):
    levels = ", ".join(f"{level.name} {count}"
                       for level, count in sorted(summary.by_level.items(), reverse=True))
    modules = ", ".join(f"{name} {count}" for name, count in top(summary.by_module, 10))
    span = "nothing" if summary.first is None else f"{summary.first:%H:%M:%S} to {summary.last:%H:%M:%S}"
    lines = [f"Entries : {summary.total} ({span})",
             f"Levels  : {levels or 'none'}",
             f"Modules : {modules or 'none'}"]
    for error in summary.errors:
        lines.append(f"  {error.level.name:8} {error.when:%H:%M:%S} [{error.module}] {mask_emails(error.message)}")
    return "\n".join(lines)

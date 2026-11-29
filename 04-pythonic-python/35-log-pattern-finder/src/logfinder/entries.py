"""One parsed log line: a dataclass, an IntEnum and a parser."""
from dataclasses import dataclass, field
from datetime import datetime
from enum import IntEnum

from .patterns import LINE, find_pairs


class Level(IntEnum):
    """An IntEnum compares like a number, so Level.ERROR >= Level.WARNING works."""
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40
    CRITICAL = 50


@dataclass(frozen=True)
class LogEntry:
    when: datetime
    level: Level
    module: str
    message: str
    fields: dict = field(default_factory=dict, compare=False)


def parse_line(line):
    """Return a LogEntry, or None if the line is damaged.

    The regular expression checks the SHAPE (for example, two digits for the month).
    datetime.strptime checks the MEANING (month 13 does not exist), so we need both.
    """
    match = LINE.match(line.strip())
    if match is None:
        return None
    try:
        when = datetime.strptime(match["when"], "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None
    message = match["message"]
    return LogEntry(when, Level[match["level"]], match["module"], message, find_pairs(message))

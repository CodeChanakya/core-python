"""Every regular expression in the project, in one place."""
import re
from functools import lru_cache

# A log line looks like:  2026-03-02 09:15:07 ERROR [payments] Card declined user=alice
# re.VERBOSE lets us spread the pattern over several lines and add comments.
LINE = re.compile(r"""
    ^(?P<when>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})   # date and time
    \s+(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)   # one of five words
    \s+\[(?P<module>[\w.-]+)\]                        # [module-name]
    \s+(?P<message>.*?)\s*$                           # the rest, without trailing spaces
""", re.VERBOSE)

PAIR = re.compile(r"\b(\w+)=(\S+)")                   # key=value (no spaces inside the value)
IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")       # four groups of 1-3 digits, joined by dots
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
DURATION = re.compile(r"\b(?P<number>\d+)(?P<unit>ms|s|m)\b")   # 30s, 250ms, 5m
SEPARATORS = re.compile(r"[,;]\s*")                   # a comma or semicolon, then any spaces


def find_pairs(message):
    """'user=alice id=7' -> {'user': 'alice', 'id': '7'}"""
    return dict(PAIR.findall(message))


def valid_ip(text):
    """The pattern only checks the shape. Each part must also be 255 or less."""
    return IP.fullmatch(text) is not None and all(int(part) <= 255 for part in text.split("."))


def find_ips(text):
    return [candidate for candidate in IP.findall(text) if valid_ip(candidate)]


def find_durations(text):
    """'Timeout after 30s then 250ms' -> [(30, 's'), (250, 'ms')]"""
    return [(int(m["number"]), m["unit"]) for m in DURATION.finditer(text)]


def mask_emails(text):
    """alice@example.com -> a***@example.com. sub() accepts a function that receives each match."""
    def hide(match):
        address = match.group()
        return address[0] + "***" + address[address.index("@"):]
    return EMAIL.sub(hide, text)


def split_items(text):
    """'a, b;c' -> ['a', 'b', 'c']"""
    return [item for item in SEPARATORS.split(text) if item]


@lru_cache(maxsize=None)
def compiled(pattern, ignore_case=False):
    """Compile a pattern once and remember it. The same call again costs nothing."""
    return re.compile(pattern, re.IGNORECASE if ignore_case else 0)


def literal(text):
    """Match text exactly. re.escape stops characters such as . and * from acting as pattern symbols."""
    return compiled(re.escape(text))


def first_tag(text, lazy):
    """Greedy .* takes as much as it can; lazy .*? takes as little as it can."""
    pattern = r"<.*?>" if lazy else r"<.*>"
    found = re.search(pattern, text)
    return found.group() if found else None

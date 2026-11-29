"""Worked answers to exercises 2, 3 and 5."""
from urllib.parse import urlencode


def build_url(base, path, **params):
    """Exercise 2: base + path + a safely encoded query string. Parameters that are None are left out,
    and a list value becomes repeated keys (?tag=a&tag=b)."""
    clean = {name: value for name, value in params.items() if value is not None}
    url = base.rstrip("/") + "/" + path.lstrip("/")
    return url + ("?" + urlencode(clean, doseq=True) if clean else "")


def backoff_delays(retries, first=0.1, factor=2, maximum=1.0):
    """Exercise 3: the pauses before each retry, growing each time but never above `maximum`."""
    delays = []
    delay = first
    for _ in range(retries):
        delays.append(min(delay, maximum))
        delay *= factor
    return delays


def parse_retry_after(value):
    """Exercise 5: the Retry-After header as whole seconds, or None if it is missing, negative or not a number."""
    if value is None:
        return None
    try:
        seconds = int(str(value).strip())
    except ValueError:
        return None
    return seconds if seconds >= 0 else None

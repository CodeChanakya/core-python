"""Turns text from a form into typed values, and says what is wrong when it cannot."""

TRUE_WORDS = {"yes", "y", "true", "t", "1", "on"}
FALSE_WORDS = {"no", "n", "false", "f", "0", "off"}


def to_int(text):
    """Convert '29' (or ' 29 ', or '+29') to 29. A fraction such as '3.5' is not accepted.

    int() itself accepts surrounding spaces and a sign, and refuses '3.5'
    and ''. It raises ValueError, which the caller can catch.
    """
    return int(text)


def to_float(text):
    """Convert '3.5' to 3.5. Accepts whole numbers too ('3' gives 3.0)."""
    value = float(text)
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError(f"not a usable number: {text!r}")  # reject 'nan' and 'inf'
    return value


def to_bool(text):
    """Convert a yes/no word to True or False.

    bool("no") would be True, and so would bool("False"): every non-empty
    string is true. A form needs its own rule, and an unknown word is an
    error, not a guess.
    """
    word = text.strip().lower()
    if word in TRUE_WORDS:
        return True
    if word in FALSE_WORDS:
        return False
    raise ValueError(f"not a yes or no answer: {text!r}")


def clean_row(row):
    """Convert one form row, a dict of text fields, into (values, problems).

    Required fields: name (text), age (int, 0 to 130), salary (float, not
    negative), newsletter (yes or no). `values` holds what could be
    converted. `problems` lists every field that could not, one message each.
    """
    values = {}
    problems = []

    name = row.get("name", "").strip()
    if name:
        values["name"] = name
    else:
        problems.append("name: it is empty")

    for field, convert, low, high in (("age", to_int, 0, 130), ("salary", to_float, 0, None)):
        try:
            number = convert(row.get(field, ""))
        except ValueError:
            problems.append(f"{field}: {row.get(field, '')!r} is not a valid {convert.__name__[3:]}")
            continue
        if number < low or (high is not None and number > high):
            problems.append(f"{field}: {number} is out of range")
        else:
            values[field] = number

    try:
        values["newsletter"] = to_bool(row.get("newsletter", ""))
    except ValueError:
        problems.append(f"newsletter: {row.get('newsletter', '')!r} is not yes or no")

    return values, problems

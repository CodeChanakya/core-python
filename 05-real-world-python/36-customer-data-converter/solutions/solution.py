"""Worked answers to exercises 2, 3 and 5."""
import json


def pretty(text):
    """Exercise 2: re-format any JSON text with two spaces and sorted keys. Bad JSON raises ValueError."""
    return json.dumps(json.loads(text), indent=2, sort_keys=True, ensure_ascii=False)


def group_rows(rows, column):
    """Exercise 3: a dict of column value -> list of rows, in the order the rows came."""
    groups = {}
    for row in rows:
        groups.setdefault(row[column], []).append(row)
    return groups


def flatten(record, separator="."):
    """Exercise 5: {'a': {'b': 1}} -> {'a.b': 1}, so a nested record fits in one CSV row."""
    flat = {}
    for key, value in record.items():
        if isinstance(value, dict):
            for inner_key, inner_value in flatten(value, separator).items():
                flat[f"{key}{separator}{inner_key}"] = inner_value
        else:
            flat[key] = value
    return flat

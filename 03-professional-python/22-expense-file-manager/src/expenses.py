"""Saving and loading expenses as CSV, and a summary as JSON."""
import csv
import json
from datetime import date
from pathlib import Path

FIELDS = ["date", "category", "amount", "note"]


def make_expense(day, category, amount, note=""):
    """Check the pieces and return one expense as a dict. The date is written as YYYY-MM-DD."""
    date.fromisoformat(day)                       # raises ValueError for a bad date
    if not category.strip():
        raise ValueError("category cannot be empty")
    if amount <= 0:
        raise ValueError("amount must be more than zero")
    return {"date": day, "category": category.strip().lower(), "amount": round(amount, 2), "note": note}


def write_expenses(path, expenses):
    """Write a whole file: a header line, then one line per expense. 'w' replaces whatever was there."""
    with open(path, "w", newline="", encoding="utf-8") as file:   # `with` closes the file for us
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def append_expense(path, expense):
    """Add one expense to the end. The header is written only when the file is new or empty."""
    path = Path(path)
    is_new = not path.exists() or path.stat().st_size == 0
    with open(path, "a", newline="", encoding="utf-8") as file:   # 'a' keeps what is there
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow(expense)


def read_expenses(path):
    """Read a file. Returns (good expenses, list of problems). A bad line is reported, not fatal.
    A file that does not exist raises FileNotFoundError: the caller decides what that means."""
    good, problems = [], []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line_number, row in enumerate(reader, start=2):      # line 1 is the header
            try:
                good.append(make_expense(row["date"], row["category"], float(row["amount"]), row["note"] or ""))
            except (ValueError, TypeError, KeyError) as error:
                problems.append(f"line {line_number}: {error}")
    return good, problems


def read_or_empty(path):
    """Like read_expenses, but a missing file counts as 'no expenses yet'."""
    try:
        return read_expenses(path)
    except FileNotFoundError:
        return [], []


def totals_by_category(expenses):
    """{category: total}, in alphabetical order of category."""
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = round(totals.get(expense["category"], 0) + expense["amount"], 2)
    return dict(sorted(totals.items()))


def month_total(expenses, month):
    """The total for a month written 'YYYY-MM'."""
    return round(sum(e["amount"] for e in expenses if e["date"].startswith(month)), 2)


def save_summary(path, expenses):
    """Write a JSON summary. sort_keys and indent make the file the same every time."""
    summary = {"count": len(expenses), "total": round(sum(e["amount"] for e in expenses), 2),
               "by_category": totals_by_category(expenses)}
    Path(path).write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return summary


def load_summary(path):
    """Read the JSON summary back."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def count_lines(path):
    """How many lines a text file has. Looping over the file reads one line at a time."""
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)

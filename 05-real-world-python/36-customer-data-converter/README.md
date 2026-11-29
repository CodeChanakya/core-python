# 36 · Customer Data Converter

**Phase 05 · Real-World Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the `csv` module (`DictReader`, `DictWriter`, quoting), the `json` module (`dumps`, `loads`, `indent`, `sort_keys`, `default=`), text encodings and `utf-8-sig`, validating every row, rejecting bad rows with a reason instead of crashing, converting files with `pathlib`.

---

## The problem

Data rarely arrives in the shape your program wants. A spreadsheet export is **CSV**: rows of text separated by commas. A web service speaks **JSON**: nested objects and lists. Both look simple and both hide traps: a name with a comma in it, a number that is really text, an Excel file that starts with an invisible marker, a date that JSON cannot store.

The Customer Data Converter reads a CSV export, checks every row, keeps the good rows as `Customer` objects and lists the bad ones with a reason. It writes the result as JSON, reads JSON back, and writes CSV again. A row is never silently fixed and never allowed to crash the run.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-36.svg"><img alt="Flow of Program 36, Customer Data Converter, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-36.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A mail room that receives parcels in two kinds of box: every parcel is opened and checked against a list, good ones go on the shelf with a label, and bad ones go back with a note saying what is wrong. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | csv implements RFC 4180 style quoting with a dialect object; DictReader maps the header to each row and stores overflow under restkey. json round trips only str-keyed dicts, lists, str, numbers, bool and None; anything else needs a default hook and a matching decoder. Reading with utf-8-sig strips a BOM; writing CSV with newline="" stops the platform from doubling line endings. |

<details>
<summary>Text version of the flow</summary>

1. **CSV text or a JSON file** (input): Read with the right encoding, so the Excel marker does not stick to the header. (`converter.py`)
2. **Split into rows** (work): csv.DictReader turns each line into a dict of text, handling quotes and commas. (`converter.py`)
3. **Check every field** (check): from_row converts and validates, raising ValueError with a reason. (`converter.py`)
4. **Keep good, list bad** (store): Good rows become Customer objects; bad rows are listed with their row number. (`converter.py`)
5. **Write CSV or JSON** (result): DictWriter quotes where needed; dumps uses sorted keys and a default hook for dates. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Runs the whole conversion on a fixed CSV with eleven rows, six of them bad. |
| 2 | [`src/converter.py`](src/converter.py) | Read `from_row` first (the checks), then the CSV and JSON functions, then `convert_file`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_converter.py`](tests/test_converter.py) | Every kind of bad row, every kind of bad JSON, and a round trip through both formats. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Reading the CSV
   5 good rows, 6 rejected
   row  4: age 'not a number' is not a whole number
   row  5: email 'dan-at-example.com' needs an @ and a dot after it
   row  6: joined '2024-13-01' is not a date (use YYYY-MM-DD)
   row  8: id 2 appeared before
   row  9: id is missing
   row 11: missing columns: email, age, city, joined

2. The good rows (a comma in a name and accents survive)
    1 Alice Johnson    34 Paris   2024-01-15
    2 Smith, Bob       28 London  2023-11-02
    3 José Álvarez     41 Madrid  2022-06-30
    7 Grace Kim        36 Seoul   2023-03-09
   10 Zoë Müller       52 Berlin  2021-09-21

3. As JSON (first two customers)
[
  {
    "age": 34,
    "city": "Paris",
    "email": "alice@example.com",
    "id": 1,
    "joined": "2024-01-15",
    "name": "Alice Johnson"
  },
  {
    "age": 28,
    "city": "London",
    "email": "bob@example.com",
    "id": 2,
    "joined": "2023-11-02",
    "name": "Smith, Bob"
  }
]

4. What JSON changes on the way
   before: {'id': 1, 'tags': ('a', 'b'), 'price': None, 'ok': True, 7: 'seven'}
   after : {'id': 1, 'tags': ['a', 'b'], 'price': None, 'ok': True, '7': 'seven'}
   tuple became a list, None became null and back, and the key 7 became the text '7'

5. Things JSON cannot store by itself
   plain dumps : Object of type date is not JSON serializable
   with default: {"day": "2026-03-02", "price": "19.99", "tags": ["a", "b"]}

6. Bad JSON
   single quotes : JSONDecodeError at line 1, column 2
   not a list    : ValueError: expected a list of customers
   bad item      : ValueError: item 1: missing columns: email, age, city, joined
   empty         : JSONDecodeError at line 1, column 1

7. Writing CSV that survives a comma and a quote
   1,"Smith, ""Jo""",jo@example.com,40,Rome,2024-01-01
   read back unchanged: True
   semicolon file: Ann Oslo

8. Converting files
   csv to json: 5 written, 6 rejected
   json to csv: 5 written
   same customers after both trips: True
   Excel file with a marker at the start: 5 written
   unknown pair: convert from .csv to .json or from .json to .csv

9. Questions about the data
   per city   : {'Berlin': 1, 'London': 1, 'Madrid': 1, 'Paris': 1, 'Seoul': 1}
   average age: 38.2 | of nothing: None
```

## What happens when you run it

1. `parse_csv` wraps the text in `io.StringIO` (a file made of a string) and gives it to `csv.DictReader`. The first line becomes the keys, and each later line becomes a dictionary of **text**.
2. Quotes are handled for you: `"Smith, Bob"` is one value, and `"Carla ""CJ"" Jones"` is `Carla "CJ" Jones`, because two quotes inside quotes mean one quote.
3. `from_row` checks the row. Each check raises `ValueError` with a message that says what is wrong and shows the bad value with `!r`, so spaces and empty text are visible. The `parse_csv` loop catches it, records `(row number, reason)` and moves on to the next row.
4. A row that repeats an id is rejected too, but only the **second** one. The first is kept.
5. `customers_to_json` turns each customer into a plain dictionary (`to_record` makes the date into text) and calls `json.dumps` with `indent=2`, `sort_keys=True` and `ensure_ascii=False`. The first two keep the same text every run, and the third keeps `José` readable.
6. `customers_from_json` goes the other way. Broken JSON raises `json.JSONDecodeError`, which has `lineno` and `colno`. JSON that is valid but the wrong shape raises a `ValueError` of our own. Items go through the same `from_row` checks, so there is one set of rules for both formats.
7. `convert_file` picks the direction from the file endings. It reads CSV with `utf-8-sig`, which silently drops an Excel marker, and writes CSV with `newline=""`, which is what the `csv` module expects.

## CSV and JSON side by side

| | CSV | JSON |
|---|---|---|
| Shape | Rows and columns | Nested objects and lists |
| Types | Everything is text | Text, numbers, `true`/`false`, `null` |
| Dates | Text | Text (no date type) |
| Good for | Spreadsheets, simple exports | Web services, nested data |
| Python module | `csv` | `json` |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `csv.DictReader(file)` | Reads rows as dictionaries, using the first line as the keys. |
| `csv.DictWriter(file, fieldnames=...)` | Writes dictionaries as rows. `writeheader()` writes the key line. |
| `lineterminator="\n"` | The line ending the writer uses. |
| `io.StringIO(text)` | A file-like object that reads from a string. |
| `newline=""` | When opening a CSV file, let the `csv` module handle line endings. |
| `json.dumps(x)` / `json.loads(text)` | Python value to JSON text / JSON text to Python value. |
| `json.dump(x, file)` / `json.load(file)` | The same, reading or writing a file directly. |
| `indent=2` | Pretty-print with two spaces. |
| `sort_keys=True` | Keys in alphabetical order, so the text is stable. |
| `ensure_ascii=False` | Keep accents as they are instead of `é`. |
| `default=function` | Called for any value JSON cannot save. |
| `json.JSONDecodeError` | A `ValueError` with `.lineno`, `.colno` and `.pos`. |
| `encoding="utf-8-sig"` | UTF-8 that ignores a leading byte order mark. |
| `date.fromisoformat` / `strptime` | `strptime` with `"%Y-%m-%d"` accepts only that exact format. |
| `raise ... from None` | Hide the lower-level error behind the clearer one. |
| `row.get(name)` | `None` instead of `KeyError` when the key is missing. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove the `int(...)` call on age | The age stays text, and `age > 120` raises `TypeError` for text. |
| Use `encoding="utf-8"` instead of `"utf-8-sig"` | Excel files fail with `header is missing: id`. |
| Drop `newline=""` when opening the CSV file | On Windows each line may end with a blank line. |
| Remove `sort_keys=True` | The JSON key order follows the dictionary, which is still stable, but a changed `to_record` reshuffles every file. |
| Skip the `seen` set | Two rows with the same id both get through. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Doing maths on CSV values | `"9" + "25"` is `"925"`, and text sorts wrongly |
| `json.dumps` of a date or `Decimal` | `TypeError: Object of type date is not JSON serializable` |
| Reading an Excel CSV as plain `utf-8` | The first key is `"﻿id"` |
| Building CSV by joining with commas | A name with a comma breaks the row |
| Catching a bare `Exception` around the parse | A programming mistake looks like a bad row |
| Using a `float` for money | `0.1 + 0.2` is not `0.3` |

## Tests

35 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `FromRowTest` | A good row, trimming, fourteen kinds of bad value, the age limits and missing or extra columns. |
| `ParseCsvTest` | Rejects with row numbers, duplicates, quotes, accents, line breaks, short rows, header problems, other delimiters and text values. |
| `JsonTest` | Round trips, stable output, dates as text, broken JSON with its position, wrong structure and nulls. |
| `JsonQuirksTest` | The `TypeError` for dates, the `default=` hook, what a round trip changes and why `Decimal`. |
| `CsvWriteTest` | Quoting only where needed, round trip and an empty list. |
| `FileTest` | CSV to JSON to CSV, the Excel marker, unknown file types and a missing file. |
| `QuestionsTest` | Counts per city and the average age, including empty data. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (35 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 37, the Contact Database, stores data in SQLite with SQL queries and transactions.

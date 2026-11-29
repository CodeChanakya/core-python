# 22 · Expense File Manager

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `open` and `with`, read / write / append modes, encodings, `csv` and `json`, `pathlib.Path`, `tempfile`, `FileNotFoundError`, bad lines in a data file, why tests never touch your real files.

---

## The problem

Variables vanish when a program ends. A file does not. To keep a list of expenses from one run to the next, the program has to write it to a file and read it back, and files bring their own problems: the file may not exist, a line may be half-written, a number may be typed as "twelve", and a program that opens a file and forgets to close it can lose data.

The Expense File Manager saves expenses to a CSV file, appends new ones, reads them back while reporting the bad lines instead of crashing, totals them by category and month, and writes a JSON summary. Everything happens in a temporary folder, so running the program or its tests never touches your own files.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-22.svg"><img alt="Flow of Program 22, Expense File Manager, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-22.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shoebox of receipts: open the box, write or read one receipt at a time, and always close the lid so nothing falls out. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | open returns a file object with a position; with closes it even after an error. csv needs newline="" to handle line endings and quoted commas. pathlib.Path joins paths portably. tempfile gives isolated storage for tests, and encoding is always stated explicitly. |

<details>
<summary>Text version of the flow</summary>

1. **An expense and a path** (input): make_expense checks the date, the category and the amount first. (`expenses.py`)
2. **Open with a mode** (work): "w" replaces, "a" adds to the end, "r" reads. with closes the file for you. (`expenses.py`)
3. **Read line by line, survive bad lines** (check): A bad date or amount is reported with its line number instead of stopping the program. (`expenses.py`)
4. **Summarise as JSON** (store): Totals per category and per month, saved with sorted keys so the file is the same every time. (`expenses.py`)
5. **Files that outlive the program** (result): main.py works in a temporary folder that is removed afterwards. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Builds a small expenses file in a temporary folder and shows what is inside. |
| 2 | [`src/expenses.py`](src/expenses.py) | Read `make_expense`, `write_expenses`, then `read_expenses`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_expenses.py`](tests/test_expenses.py) | Every test makes its own temporary folder. |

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
Does the file exist yet? False
read_or_empty on a missing file: ([], [])

--- expenses.csv
date,category,amount,note
2026-03-02,food,250.5,lunch
2026-03-05,travel,1200,train
2026-03-09,food,99.99,snacks
2026-04-01,rent,15000,"April, paid early"

Read 4 good lines and 3 problems:
   line 6: day is out of range for month
   line 7: could not convert string to float: 'twelve'
   line 8: category cannot be empty
Lines in the file, header included: 8

Totals by category: {'food': 350.49, 'rent': 15000.0, 'travel': 1200.0}
March total: 1550.49
April total: 15000.0

--- summary.json
{
  "by_category": {
    "food": 350.49,
    "rent": 15000.0,
    "travel": 1200.0
  },
  "count": 4,
  "total": 16550.49
}

Round trip equal: True
Files in the folder: ['expenses.csv', 'summary.json']
After the with block the folder exists: False
```

## What happens when you run it

1. `tempfile.TemporaryDirectory()` creates an empty folder and deletes it, with everything inside, when the `with` block ends. The program never writes anywhere you did not expect.
2. `write_expenses` opens the file in `"w"` mode, writes a header, and writes each dict as a row. The `csv` module puts quotes around fields that contain commas.
3. `append_expense` opens in `"a"` mode, so the old lines stay. It checks `path.stat().st_size` to decide whether the header is needed.
4. `main.py` then appends three broken lines by hand, to imitate a file that someone edited.
5. `read_expenses` calls `make_expense` on every row. A bad row raises inside the `try`, is turned into `"line 7: ..."`, and the loop carries on.
6. `save_summary` writes JSON with `sort_keys=True` and `indent=2`, so the file is identical on every run.

## Opening a file

```python
with open(path, "w", newline="", encoding="utf-8") as file:
    file.write("text")
```

| Mode | Meaning | If the file exists | If it does not |
|---|---|---|---|
| `"r"` (default) | read | read it | `FileNotFoundError` |
| `"w"` | write | **emptied first** | created |
| `"a"` | append | add to the end | created |
| `"x"` | create only | `FileExistsError` | created |
| add `"b"` | binary (`"rb"`, `"wb"`) | | for images and other non-text files |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `with open(...) as file:` | Open, use, and close **even if an error happens** inside. |
| `encoding="utf-8"` | Say how characters become bytes. Without it the default depends on the operating system. |
| `newline=""` | Required for `csv` files, so line endings are not changed twice. |
| `for line in file:` | One line at a time, so a huge file does not fill memory. |
| `file.read()` / `file.readlines()` | The whole content as one text / as a list of lines. |
| `Path(folder) / "a.csv"` | Join path parts with `/`, correct on every operating system. |
| `path.exists()`, `path.name`, `path.read_text()` | Check, get the file name, read the whole file. |
| `csv.DictWriter` / `csv.DictReader` | Write and read rows as dicts with named columns. |
| `json.dumps(x, indent=2, sort_keys=True)` | Turn dicts and lists into text. `json.loads` turns it back. |
| `except FileNotFoundError:` | Catch one specific error. Program 23 covers `try` in full. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `"a"` to `"w"` in `append_expense` | Each append wipes the file first. `test_append_keeps_old_lines...` fails. |
| Remove `newline=""` | On Windows, blank lines appear between rows. On Linux nothing seems wrong, which hides the bug. |
| Remove `encoding="utf-8"` | Works until the text contains `é` or `☕` on a machine whose default is different. |
| Remove the `try` in `read_expenses` | The first bad line stops the whole read. |
| Write `open(...)` without `with` | The file stays open until Python cleans up, and written data may not reach the disk yet. |

## Common mistakes

| Mistake | What you see |
|---|---|
| A wrong path or folder | `FileNotFoundError: [Errno 2] No such file or directory: 'expenses.csv'` |
| Writing to a file opened with `"r"` | `io.UnsupportedOperation: not writable` |
| `"w"` on a file you meant to add to | The old content is gone, with no warning |
| Reading an open file a second time | An empty result, no error |
| Tests that write to a fixed filename | They break each other and leave files behind. Use a temporary folder. |

## Tests

21 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `MakeExpenseTest` | A good expense, an impossible date, text for a date, an empty category and an amount that is zero or negative. |
| `ReadWriteTest` | A round trip with commas and quotes inside fields, the header, replace versus append, one header only, Unicode, a missing file and `read_or_empty`. |
| `BadLinesTest` | Bad lines reported with their numbers, a missing column and an empty file. |
| `TotalsTest` | Totals sorted and rounded, nothing at all, a month, a stable JSON file and a JSON round trip. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (21 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 23, the Safe Calculator, handles errors on purpose with `try` and `except`, and raises its own.

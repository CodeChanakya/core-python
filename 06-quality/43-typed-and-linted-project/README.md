# 43 · Typed and Linted Project

**Phase 06 · Quality** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: type hints, `mypy --strict`, `ruff check`, `pyproject.toml` tool settings, `NewType`, `Literal`, `TypedDict`, `Protocol`, generics with the Python 3.12 syntax (`def first[T](...)`), `X | None` and narrowing, and a quality gate that runs both tools and reports every finding by code and line.

---

## The problem

Tests only find the mistakes you thought to test for. Two kinds of tool find a different set without running the code at all. A **type checker** (`mypy`) reads your type hints and proves that you never pass text where a number is needed, or call `.upper()` on something that might be `None`. A **linter** (`ruff`) reads the code for unused imports, mutable default arguments, `== None` and hundreds of other known traps. Both run in a second, on every file, before anyone runs the program.

The Phase 6 project is a small, fully typed money **ledger** in `src/ledger/` that passes `mypy --strict` and `ruff check` with no findings, and a **quality gate** in `src/qualitygate/` that runs both tools from Python and reports each finding as a tool, a file, a line and a code. Two deliberately broken sample files show what each tool catches. The tests run the gate on the project itself, so a type or style mistake in this program fails its own test run.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-43.svg"><img alt="Flow of Program 43, Typed and Linted Project, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-43.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A proofreader goes through the manuscript with a red pen before it goes to print, flagging every mistake of a known kind, without ever reading the story aloud. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | mypy performs static analysis on annotations: it infers types of expressions, narrows unions after checks like is None, and reports an error code per rule. ruff is a fast linter and formatter written in Rust, with rule families selected in pyproject.toml. Both exit non-zero on findings, which is what makes them usable as a CI gate; their messages change between versions, their codes do not. |

<details>
<summary>Text version of the flow</summary>

1. **Code and settings** (input): Source files with type hints, and the rules in pyproject.toml. (`pyproject.toml`)
2. **Run the type checker** (work): mypy --strict reads the hints and follows each value through the code. (`src/qualitygate/checks.py`)
3. **Run the linter** (check): ruff checks style and known bug patterns in a fraction of a second. (`src/qualitygate/checks.py`)
4. **Findings as data** (store): Each finding becomes a tool, a file, a line and a stable code. (`src/qualitygate/checks.py`)
5. **A clean gate, or a list** (result): No findings means the code may merge. Otherwise, the exact lines to fix. (`tests/test_quality_gate.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Loads transactions, prints a statement, then runs both tools on a good and a bad file. |
| 2 | [`pyproject.toml`](pyproject.toml) | The settings for `mypy` and `ruff`. Short, and the most useful file to copy into your own projects. |
| 3 | [`src/ledger/types.py`](src/ledger/types.py) | `NewType`, `Literal` and `TypedDict`: names that stop you mixing things up. |
| 4 | [`src/ledger/model.py`](src/ledger/model.py) | A frozen dataclass and a `Ledger` that returns `Transaction | None` honestly. |
| 5 | [`src/ledger/parsing.py`](src/ledger/parsing.py) | Turning text into typed values, with one error type for every bad line. |
| 6 | [`src/ledger/generic.py`](src/ledger/generic.py) | A generic function, a bounded type variable and a `Protocol`. |
| 7 | [`samples/bad_types.py`](samples/bad_types.py) | Six type mistakes, one per line. Find them before `mypy` does. |
| 8 | [`src/qualitygate/checks.py`](src/qualitygate/checks.py) | Running `mypy` and `ruff` as programs and reading what they print. |
| 9 | [`tests/test_quality_gate.py`](tests/test_quality_gate.py) | The project checks itself. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

From Phase 6 on, the tests use pytest. Install the tools once from the repo root with `python3 -m pip install -r requirements-dev.txt`.

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the pytest tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Loading typed transactions
    loaded 7, refused 3
    line 8: expected 5 fields, found 1
    line 9: '2026-13-01' is not a date like 2026-06-15
    line 10: 'ten' is not an amount

2. The statement
    2026-06-01  Salary        $2,500.00  employer -> bank
    2026-06-02  Rent            $900.00  bank -> landlord
    2026-06-03  Groceries        $84.35  bank -> shop
    2026-06-05  Coffee beans     $12.50  bank -> shop
    2026-06-09  Groceries        $61.20  bank -> shop
    2026-06-10  Book             $19.00  bank -> shop
    2026-06-15  Refund           $25.00  shop -> bank

    bank         $1,447.95
    employer   ($2,500.00)
    landlord       $900.00
    shop           $152.05

3. Questions that may have no answer return None
    find('bonus')  : None
    find('rent')   : Rent -> $900.00

4. mypy --strict on the ledger package
    (no findings)

5. mypy on samples/bad_types.py (path:line code)
    samples/bad_types.py:10 return-value
    samples/bad_types.py:19 union-attr
    samples/bad_types.py:23 arg-type
    samples/bad_types.py:24 assignment
    samples/bad_types.py:25 attr-defined
    samples/bad_types.py:26 call-arg

6. ruff on samples/bad_style.py
    samples/bad_style.py:1 F401
    samples/bad_style.py:2 F401
    samples/bad_style.py:3 F403
    samples/bad_style.py:6 B006
    samples/bad_style.py:8 F841
    samples/bad_style.py:9 E711

7. ruff on the ledger package
    (no findings)

8. Type hints are not checked when the program runs
    parse_amount(12) fails only because of what the function does with it: AttributeError
    mypy would have refused that line before the program ever started
```

## What happens when you run it

1. `load` reads `data/transactions.csv`, line by line, and turns each good line into a `Transaction`. A bad line is not fatal: it becomes a message such as `line 8: expected 5 fields, found 1`, and the loader carries on.
2. The `Ledger` refuses a zero amount or a transfer to the same account, and keeps its entries so that `.entries` is always oldest first. Balances always add up to zero, because money only moves.
3. `find` returns `Transaction | None`. That `| None` is the whole point: a caller who forgets to check cannot get past `mypy`.
4. `run_mypy` starts `mypy` as a separate program with the settings from `pyproject.toml`, reads each output line, and keeps the **file, line and error code**. `run_ruff` does the same with `ruff`'s JSON output.
5. The same two tools are then pointed at the deliberately bad samples, and at the ledger itself, which must come back clean.

## The two tools

| | `mypy` (type checker) | `ruff` (linter) |
|---|---|---|
| Looks at | the types of values flowing through the code | patterns known to be wrong or untidy |
| Needs | type hints in your code | nothing |
| Finds | passing a `str` where an `int` is needed, using `None` as a value, a missing argument | unused imports and variables, `== None`, a mutable default, unsorted imports |
| Run it | `python3 -m mypy --strict src` | `python3 -m ruff check src` |
| Fix automatically | no | `python3 -m ruff check --fix src` |
| Speed | a few seconds | a fraction of a second |

Both exit with a non-zero code when they find something, and that is what a CI job needs.

## Type hints you will use every day

| You write | It means |
|---|---|
| `def f(x: int) -> str` | takes an int, returns a str |
| `str \| None` | a str, or None. You must check before using it. |
| `list[int]`, `dict[str, float]`, `tuple[int, ...]` | containers and what is inside them |
| `Sequence[T]`, `Iterable[T]` | accept any list, tuple or generator (better than `list` for inputs) |
| `Callable[[int], str]` | a function that takes an int and returns a str |
| `NewType("Cents", int)` | a distinct type: `mypy` will not accept any old `int` as `Cents` |
| `Literal["a", "b"]` | only those exact values |
| `TypedDict` | a dict with a fixed set of named keys |
| `Protocol` | "anything with these methods", no inheritance needed |
| `def first[T](items: Sequence[T]) -> T \| None` | a generic function (Python 3.12 syntax): the answer has the same type as the items |
| `[K: Hashable]` | the type variable must be something that can be a dict key |
| `# type: ignore[code]` | silences one error of one kind on one line. Use rarely, with the code. |

## Narrowing: how `mypy` follows your checks

```python
owner = find_owner(owners, "ana")      # str | None
owner.upper()                          # error: [union-attr]
if owner is None:
    return "nobody"
owner.upper()                          # fine: here mypy knows it is a str
```

After `if x is None: return`, the rest of the function knows `x` is not `None`. `isinstance`, `if x:` and `in` checks narrow too.

## What the `strict` setting adds

`strict = true` turns on a bundle: every function needs hints, no untyped calls, no silent `Any`, no unused `# type: ignore`. Starting strict on new code is far easier than adding it later. For old code, start with plain `mypy` and tighten one module at a time.

## What changes if you change the code

| Change | What the gate says |
|---|---|
| Change a return hint from `Cents` to `str` | `mypy` `[return-value]` on the `return` line |
| Remove the `-> None` of a method | `mypy` `[no-untyped-def]` under `--strict` |
| `import os` without using it | `ruff` `F401` |
| Write `if x == None` | `ruff` `E711` |
| Put imports in the wrong order | `ruff` `I001`, fixed by `ruff check --fix` |
| Add a `Row` key in a dict literal that `Row` does not have | `mypy` `[typeddict-unknown-key]` |

## Common mistakes

| Mistake | What you see |
|---|---|
| Believing hints stop bad calls at run time | `double("21")` quietly gives `"2121"` |
| `# type: ignore` to make an error go away | The bug is still there; and `strict` flags an unused ignore |
| `list[int]` for an input that is only read | A caller with a tuple is refused. Use `Sequence[int]` |
| Hints on some functions only | `mypy` skips the unannotated bodies and finds nothing there |
| Checking only on your own machine | Different results on someone else's. Run both tools in CI |
| Fixing the message instead of the cause | Rewording code until the warning goes, with the bug intact |
| Comparing tool messages in tests | They change between versions. Compare the **code** and the **line** |

## Versions

The expected output was produced with the `mypy` and `ruff` versions listed in the Verification section below. A newer version may word a message differently, which is why this program prints only the file, line and code. If a newer version finds something new, `./run.sh --check` will show the difference, and that is the tool doing its job.

## Tests

63 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_model.py` | Ledger rules: oldest first, balances adding to zero, positive amounts, `find` returning `None`, `largest` tie-breaks and frozen transactions. |
| `test_parsing.py` | Ten good amounts, seven bad ones, fields and dates, and a `load` that explains each bad line. |
| `test_report_and_generic.py` | Formatting, the statement, `first`, `group_by` and a `Protocol` satisfied without inheriting. |
| `test_quality_gate.py` | The project passes `mypy --strict` and `ruff`; the bad samples fail with exactly the planned codes, on exactly the planned lines. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 19 tests. Try them first.

## Verification

Tools used: pytest 9.1.1, mypy 2.3.1, ruff 0.17.6. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (63 tests) and `./run.sh --solutions` passes (19 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Phase 7 begins with Program 44, Background Report Generator, where reports are built on several threads at once with `ThreadPoolExecutor`, and shared data needs protecting.

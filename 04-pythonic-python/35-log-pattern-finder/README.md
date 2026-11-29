# 35 · Log Pattern Finder

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: regular expressions: `match`, `search`, `fullmatch`, `findall`, `sub`, `split`, groups and named groups, `re.VERBOSE`, greedy and lazy matching, `re.escape`, plus a Phase 4 project that joins generators, decorators, context managers, dataclasses, Enum, collections, itertools and datetime.

---

## The problem

Every real system writes logs, and logs are text. Somewhere inside thousands of lines is the one error, the one user, the one address you need. A **regular expression** is a pattern for text: "four digits, a dash, two digits" describes a date without naming any date. Python's `re` module finds, cuts out and rewrites text that fits a pattern.

The Log Pattern Finder is the project that closes Phase 4. It reads a log file lazily with a generator, uses a regular expression to turn each line into a `LogEntry` dataclass with an `IntEnum` level, caches compiled patterns with a decorator, counts with `collections`, groups repeated lines with `itertools`, and masks e-mail addresses before printing. Damaged lines are counted, not allowed to crash the run.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-35.svg"><img alt="Flow of Program 35, Log Pattern Finder, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-35.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A post-room sorter holding a stencil with cut-out windows: each envelope is laid under it, the date, level and module show through the windows, and envelopes that do not fit go into the damaged tray. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A compiled pattern is an automaton-like object reused across calls; re.compile is cached internally but lru_cache makes the reuse explicit. match anchors at the start, search scans, fullmatch needs the whole string. Lazy quantifiers backtrack less on wide inputs, and a generator reading under with keeps memory flat however large the file is. |

<details>
<summary>Text version of the flow</summary>

1. **A log file, line by line** (input): A generator reads one line at a time inside a with block. (`reader.py`)
2. **Match the pattern** (work): One regular expression with named groups cuts out date, level, module and message. (`patterns.py`)
3. **Check the meaning** (check): strptime rejects month 32, and an unknown level is not matched, so the line is counted as damaged. (`entries.py`)
4. **Build a LogEntry** (store): A frozen dataclass with an IntEnum level and the key=value fields. (`entries.py`)
5. **Filter, count, print** (result): Chained filters, Counter and groupby give the report, with e-mails masked. (`report.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Runs the whole project on a fixed log written to a temporary folder. |
| 2 | [`src/logfinder/patterns.py`](src/logfinder/patterns.py) | Start here. Every regular expression lives in this one file, each with a comment. |
| 3 | [`src/logfinder/entries.py`](src/logfinder/entries.py) | Turns a matched line into a `LogEntry`, and refuses impossible dates. |
| 4 | [`src/logfinder/reader.py`](src/logfinder/reader.py) | A generator that reads one line at a time, plus small filters you can chain. |
| 5 | [`src/logfinder/report.py`](src/logfinder/report.py) | Counting, grouping and the text report. |
| 6 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 7 | [`tests/test_logfinder.py`](tests/test_logfinder.py) | Patterns, parsing, reading, filtering and reporting, each tested alone. |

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
1. Parsing one line
   ERROR payments | Card declined user=alice id=4821
   fields: {'user': 'alice', 'id': '4821'}
   regex groups: {'when': '2026-03-02 09:01:40', 'level': 'ERROR', 'module': 'payments', 'message': 'hi'}

2. Reading lazily
   before reading anything, damaged lines found: []
   first entry: app | Service started version=2.4.1
   entries read: 13 | damaged line numbers: [5, 15, 16]
   (the three damaged lines: no timestamp, month 32, lower-case level)

3. The summary
Entries : 13 (09:00:01 to 11:00:05)
Levels  : CRITICAL 1, ERROR 4, WARNING 2, INFO 5, DEBUG 1
Modules : auth 4, app 3, payments 3, db 2, cache 1
  ERROR    09:01:40 [payments] Card declined user=alice id=4821 ip=10.0.0.7
  ERROR    09:17:30 [db] Timeout after 30s host=db1.internal
  ERROR    09:17:31 [db] Timeout after 30s host=db1.internal
  CRITICAL 10:02:50 [auth] Account locked user=bob ip=10.0.0.9 contact=b***@example.com
  ERROR    10:20:13 [payments] Card declined user=dave id=4830 ip=192.168.1.20

4. Filtering with chained generators
   warnings or worse in auth: [('09:01:12', 'WARNING'), ('10:02:44', 'WARNING'), ('10:02:50', 'CRITICAL')]
   between 09:15 and 09:31 : ['Payment ok user=caro', 'Timeout after 30s ho', 'Timeout after 30s ho', 'Hit ratio 0.93']

5. Searching by pattern
   'declined user=...' : ['alice', 'dave']
   same pattern again  : 2 found; cache hits: 1
   ignoring case       : 2
   exact text 'ratio 0.93': 1
   the pattern 'ratio 0.93' also matches 'ratio 0x93': True

6. Counting
   failed logins : [('bob', 2)]
   busiest hours : [(9, 8), (10, 4)]
   ip addresses  : [('10.0.0.9', 3), ('10.0.0.7', 2), ('192.168.1.20', 1)]
   repeated lines: [('db', 'Timeout after 30s host=db1.internal', 2)]

7. Small pattern tools
   find_durations: [(30, 's'), (250, 'ms'), (5, 'm')]
   valid_ip      : {'10.0.0.7': True, '300.1.1.1': False, '1.2.3': False}
   find_ips      : ['10.0.0.7', '192.168.1.20']
   mask_emails   : write to a***@example.com or b***@mail.co.uk
   split_items   : ['red', 'green', 'blue', 'pink']
   greedy vs lazy: <b>bold</b> vs <b>
```

## What happens when you run it

1. `main.py` writes a fixed log to a temporary folder and reads it back through `read_entries`, a **generator**. Nothing is read until the first `next()`.
2. For each line, `parse_line` runs the `LINE` regular expression. It has four **named groups**: `when`, `level`, `module` and `message`. `match["level"]` reads one of them.
3. The pattern only checks the shape. `2026-03-32` has the shape of a date, so the regex accepts it. Then `datetime.strptime` is asked, and it raises `ValueError`, so the line goes to the damaged list. A level written as `info` fails the pattern itself, because it lists only upper-case words.
4. A good line becomes a `LogEntry`. Its `level` is an `IntEnum`, so `Level.ERROR >= Level.WARNING` works like comparing numbers, and `at_least` is one short line.
5. Filters are generators too, so they chain: `in_modules(at_least(read_entries(path), Level.WARNING), "auth")` still reads one line at a time.
6. `compiled` is wrapped in `@lru_cache`. Calling it a second time with the same pattern returns the same object, and `cache_info().hits` counts the saved work.
7. `report` counts with `Counter`, sorts ties alphabetically so the output never varies, groups neighbours with `itertools.groupby`, and hides addresses with `re.sub` before anything is printed.

## The pattern, piece by piece

```text
^(?P<when>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})    start of line, then the date and time
\s+(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)    one or more spaces, then one of the five words
\s+\[(?P<module>[\w.-]+)\]                         a name in square brackets
\s+(?P<message>.*?)\s*$                            the message, then end of line
```

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `r"..."` | A raw string: backslashes stay as written, which patterns need. |
| `\d` / `\w` / `\s` | A digit, a letter or digit or underscore, a space. |
| `.` | Any character except a newline. Use `\.` for a real dot. |
| `*`, `+`, `?` | Zero or more, one or more, zero or one. |
| `{4}` | Exactly four. `{1,3}` means one to three. |
| `[abc]` / `[^abc]` | One of these characters / any character except these. |
| `a|b` | `a` or `b`. |
| `^` and `$` | Start and end of the text. |
| `\b` | A word boundary: the edge between a letter and a non-letter. |
| `( ... )` | A group. `match.group(1)` or `match[1]` reads it. |
| `(?P<name> ... )` | A named group, read with `match["name"]`. |
| `(?: ... )` | A group used only for grouping, not remembered. |
| `.*?` | Lazy: take as little as possible. `.*` is greedy. |
| `re.match` | The pattern must fit at the **start**. |
| `re.search` | Look anywhere in the text. |
| `re.fullmatch` | The pattern must fit the **whole** text. |
| `re.findall` / `finditer` | All matches as a list of strings / of match objects. |
| `re.sub(p, repl, text)` | Replace matches. `repl` can be a function. |
| `re.split(p, text)` | Cut the text at each match. |
| `re.escape(text)` | Turn text into a pattern that matches it exactly. |
| `re.VERBOSE` | Allow spaces and `#` comments inside the pattern. |
| `@lru_cache` | Remember results of a function for the same arguments. |
| `IntEnum` | An Enum whose members are also integers. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Use `re.match` where `search` is used in `matching` | Only messages that begin with the pattern are found. |
| Change `.*?` to `.*` in the message group | The text is the same here, because of `\s*$`, but on other patterns greedy takes too much. |
| Remove `strptime` from `parse_line` | Month 32 is accepted as a valid entry, and later date maths fails. |
| Remove `@lru_cache` | Same results, but the pattern is rebuilt on each call. |
| Remove `sorted(...)` from `top` | Ties come out in the order the items were first seen. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Using the result of `search` without checking | `AttributeError: 'NoneType' object has no attribute 'group'` |
| `.*` where `.*?` is meant | A match far longer than expected |
| An unescaped `.` in an address pattern | `10.0.0.7` also matches `10x0y0z7` |
| Checking dates only with a pattern | Month 13 and 30 February pass |
| Building a pattern from user text without `re.escape` | Symbols in the text change what is matched |
| Reading a generator twice | The second pass is empty |

## Tests

31 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `PatternsTest` | Pairs, IP shape and range, durations, masking, splitting, greedy against lazy, escaping, the cache and named groups. |
| `ParseTest` | A good line, seven kinds of damaged line, level comparison and frozen entries. |
| `ReaderTest` | Good and bad lines, laziness, a missing file, and every filter alone and chained. |
| `ReportTest` | The summary, an empty log, ties, logins, IP counts, busiest hours, repeated lines and e-mail masking. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (31 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Phase 5 starts with Program 36, the Customer Data Converter, which reads and writes JSON and CSV files.

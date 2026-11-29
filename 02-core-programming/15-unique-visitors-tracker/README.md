# 15 · Unique Visitors Tracker

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: sets, no duplicates, `add` / `discard` / `remove`, union `|`, intersection `&`, difference `-`, symmetric difference `^`, subset tests, fast membership, set comprehensions.

---

## The problem

A website had 1,200 page views today. How many different people was that? Counting views is easy. Counting people means never counting anyone twice, and that is exactly what a set does: it keeps one copy of each value and quietly ignores the rest.

The Unique Visitors Tracker keeps the visitors of three days as sets and answers the questions a site owner asks: who came on all three days, who is new today, who came on Monday but never came back, and who came on exactly one day.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-15.svg"><img alt="Flow of Program 15, Unique Visitors Tracker, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-15.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A guest book that refuses to write a name twice: sign in as often as you like, and the book shows each name once. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A set is a hash table of unique, hashable items with average constant-time membership tests. Operators mirror mathematics: union, intersection, difference, symmetric difference and subset. Iteration order is not part of the contract. |

<details>
<summary>Text version of the flow</summary>

1. **Visits as a list with repeats** (input): Seven visits on Monday, five different names. (`main.py`)
2. **set() removes repeats** (work): Each day becomes a set of different people. (`tracker.py`)
3. **Combine days with operators** (check): & both, | either, - only the first, ^ exactly one of the two. (`tracker.py`)
4. **Sort before printing** (store): Sets have no order, so main.py prints sorted(...) for a fixed result. (`main.py`)
5. **Answers about the visitors** (result): Returning, new, lost, regulars and one-timers. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Three days of visits, with every set operation shown once. |
| 2 | [`src/tracker.py`](src/tracker.py) | Eight short functions. Each one is a single set operation. |
| 3 | [`expected-output.txt`](expected-output.txt) | Sets are printed sorted, so the output is the same on every run. |
| 4 | [`tests/test_tracker.py`](tests/test_tracker.py) | Compares sets with `assertEqual`, which ignores order. |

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
Monday had 7 visits.
But only 4 different people.

Monday:                     ['asha', 'bilal', 'chitra', 'dev']
Tuesday:                    ['asha', 'dev', 'esha', 'farid']
Wednesday:                  ['asha', 'bilal', 'dev', 'gita']

Mon and Tue (&):            ['asha', 'dev']
New on Tuesday (-):         ['esha', 'farid']
Lost after Monday (-):      ['bilal', 'chitra']
Either day (|):             ['asha', 'bilal', 'chitra', 'dev', 'esha', 'farid']
One day only (^):           ['bilal', 'chitra', 'esha', 'farid']

Ever seen:                  ['asha', 'bilal', 'chitra', 'dev', 'esha', 'farid', 'gita']
Came every day:             ['asha', 'dev']
Came exactly once:          ['chitra', 'esha', 'farid', 'gita']
Is asha a regular? True
Is bilal a regular? False
Did the whole team come on Wednesday? True

Adding zoya twice leaves 1 item.
discard of a missing item: fine
An empty set is written set(), not {}: dict set
```

## What happens when you run it

1. `tracker.unique(MONDAY_VISITS)` calls `set(...)` on seven visits and keeps five distinct names.
2. `monday & tuesday` is everyone in both. `tuesday - monday` is who is new. `monday ^ tuesday` is who is in exactly one of them.
3. `came_every_day` copies the first day (`set(days[0])`), then keeps intersecting with each other day.
4. The output is printed through `sorted(...)`. A set has no order, and the order can differ from one run to the next, so sorting is what makes this output repeatable.

## The operators

For `a = {1, 2, 3}` and `b = {3, 4}`:

| Operator | Name | Result | In words |
|---|---|---|---|
| `a \| b` | union | `{1, 2, 3, 4}` | in either |
| `a & b` | intersection | `{3}` | in both |
| `a - b` | difference | `{1, 2}` | in `a`, not in `b` |
| `a ^ b` | symmetric difference | `{1, 2, 4}` | in one, not both |
| `a <= b` | subset | `False` | everything in `a` is in `b` |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `set(items)` | A set made from any iterable, with repeats removed. |
| `{1, 2, 3}` | A set written out. `{}` alone is an empty dictionary. |
| `s.add(x)` | Add one item. Adding it again changes nothing. |
| `s.discard(x)` | Remove if present, no complaint if missing. |
| `s.remove(x)` | Remove, and `KeyError` if missing. |
| `x in s` | Membership test. Fast even for a very large set. |
| `s \|= other` | Add all of `other` into `s`. Also `&=`, `-=` and `^=`. |
| `{p for p in xs if ...}` | A set comprehension, built like a list one (Program 17). |
| `sorted(s)` | A list in order. Use it whenever you print a set. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `set(visits)` to `list(visits)` | Repeats come back, and `&` fails with a `TypeError`. |
| Print a set without `sorted` | Works, but the order is not promised and `expected-output.txt` could stop matching. |
| `result = set(days[0])` to `result = days[0]` | `&=` changes the first day itself. `test_came_every_day_does_not_change_the_first_day` fails. |
| `discard` to `remove` | The same until the item is missing, then a `KeyError`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `visitors = {}` then `visitors.add(...)` | `AttributeError: 'dict' object has no attribute 'add'` |
| `{[1, 2]}` | `TypeError: unhashable type: 'list'` |
| `s.remove(x)` on a missing item | `KeyError: 'zoya'` |
| Expecting `s[0]` to work | `TypeError`: sets have no positions |
| Relying on the print order of a set | Different order on another machine or run |

## Tests

19 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `OperationsTest` | Unique, intersection, both differences, symmetric difference and union (including no days). |
| `GroupQuestionsTest` | Came every day, the first day left alone, no days, exactly once, regulars and subset tests. |
| `SetBehaviourTest` | Order does not matter, `{}` is a dict, `remove` against `discard`, and a list that cannot be added. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 3 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (19 tests) and `./run.sh --solutions` passes (3 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 16, the Phone Book, uses dictionaries: look things up by name instead of by position.

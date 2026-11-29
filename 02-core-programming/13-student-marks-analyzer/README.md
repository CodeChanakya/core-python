# 13 · Student Marks Analyzer

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: lists, indexing and negative indexes, slicing, `append` / `insert` / `remove` / `pop`, `sorted` versus `sort`, copying a list, `len`, `sum`, `min`, `max`.

---

## The problem

A teacher has twelve marks and three questions: what is the average, who did best, and who needs help? Ten separate variables would be silly. A list holds the whole class in one value, in order, and lets you ask questions about all of it.

The Student Marks Analyzer works on a list of marks and a list of names: totals, average, median, the top three, a ranking, a curve that adds marks without changing the original, and the edits (`append`, `insert`, `remove`, `pop`) that change a list in place.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-13.svg"><img alt="Flow of Program 13, Student Marks Analyzer, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-13.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A class register on a clipboard: one sheet holds every mark in order, and you can read it, copy it, or write on it. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A list is a mutable sequence of references. Assignment binds a second name to the same object. Methods that mutate return None by convention. Slices copy shallowly. sorted is stable, which keeps ties in input order. |

<details>
<summary>Text version of the flow</summary>

1. **Two lists, names and marks** (input): Eight students in the same order in both lists. (`main.py`)
2. **Read: index, slice, loop** (work): marks[0], marks[-1], marks[2:5], and for mark in marks. (`analyzer.py`)
3. **Ask about the whole list** (check): sum, len, min, max and sorted give a total, an average and a median. (`analyzer.py`)
4. **Change in place, or make a copy** (store): append, insert, pop and sort change the list. sorted and a comprehension return a new one. (`analyzer.py`)
5. **A report of the class** (result): Ranking, curve, counts and edits, printed in order. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | One class of eight students, analysed step by step. |
| 2 | [`src/analyzer.py`](src/analyzer.py) | Twelve small functions. Note which ones change the list and which return a new one. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_analyzer.py`](tests/test_analyzer.py) | Includes tests that the input list is left alone. |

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
Marks: [92, 75, 59, 40, 39, 88, 75, 67]
First and last: 92 67
Middle three: [59, 40, 39]
Every second mark: [92, 59, 39, 75]
Reversed: [67, 75, 88, 39, 40, 59, 75, 92]

Total: 535
Average: 66.88
Median: 71.0
Top three: [92, 88, 75]
Original unchanged: True

Best: ('Asha', 92)
Worst: ('Esha', 39)
Above average: ['Asha', 'Bilal', 'Farid', 'Gita', 'Hari']
Counts (90+, 75-89, 40-74, <40): [1, 3, 3, 1]

Ranking:
  1. Asha     92
  2. Farid    88
  3. Bilal    75
  4. Gita     75
  5. Hari     67
  6. Chitra   59
  7. Dev      40
  8. Esha     39

With a 5 mark curve: [97, 80, 64, 45, 44, 93, 80, 72]
Still the same: True

After a late student: 9 marks, last three [75, 67, 81]
Dropped Dev, who had 40 - now 8 students
insert(0, 100) puts a mark first: [100, 92, 75]
Is 59 in the list? True | how many 75s? 2
```

## What happens when you run it

1. `list(NAMES)` makes copies so the module constants are never changed by the run.
2. `marks[0]` is the first mark, `marks[-1]` the last, `marks[2:5]` the items at positions 2, 3 and 4.
3. `analyzer.average(marks)` uses `sum` and `len`, and refuses an empty list.
4. `analyzer.ranking` joins the two lists with `zip`, then sorts the pairs by the second item, highest first.
5. `with_curve` builds a **new** list. `main` then shows that `marks` is still the same.
6. `add_late_mark`, `drop_student` and `insert` change the lists **in place**, and the lengths show it.

## Positions and slices

```
position:   0    1    2    3    4    5    6    7
marks:     92   75   59   40   39   88   75   67
negative:  -8   -7   -6   -5   -4   -3   -2   -1
```

| Expression | Result | Meaning |
|---|---|---|
| `marks[0]` | 92 | The first item |
| `marks[-1]` | 67 | The last item |
| `marks[2:5]` | `[59, 40, 39]` | From 2 up to, not including, 5 |
| `marks[:3]` | first three | Leave out the start |
| `marks[-3:]` | last three | Leave out the end |
| `marks[::2]` | every second | The third number is the step |
| `marks[::-1]` | reversed | A negative step walks backwards |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `[]` | An empty list. `[1, 2, 3]` is a list of three. |
| `len(x)` | How many items. |
| `x.append(v)` | Add one item to the end (changes `x`). |
| `x.insert(i, v)` | Add `v` at position `i`, moving the rest along. |
| `x.pop(i)` | Remove and return the item at `i`; the last one if no `i` is given. |
| `x.remove(v)` | Remove the first item equal to `v`. |
| `x.index(v)` | The position of the first `v`; `ValueError` if absent. |
| `x.count(v)` | How many times `v` appears. |
| `v in x` | True if `v` is in the list. |
| `x.sort()` | Sort in place and return `None`. |
| `sorted(x)` | A new sorted list. `x` is not touched. |
| `list(x)` or `x[:]` | A shallow copy. |
| `zip(a, b)` | Pairs the first of `a` with the first of `b`, and so on. |
| `enumerate(x, start=1)` | Pairs a counter with each item. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `sorted(marks)` to `marks.sort()` in `median` | The caller's list gets sorted. `test_median_does_not_sort_the_original` fails. |
| `reverse=True` removed in `ranking` | The worst student is first. |
| `mean = average(marks)` to `mean = 75` | Works until the data changes. A hidden number is a bug waiting. |
| `list(NAMES)` to `NAMES` in `main` | The run edits the constants, so a second call to `main()` starts from changed data. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `marks[len(marks)]` | `IndexError: list index out of range` |
| `backup = marks` meant as a copy | No error. Both names change together. |
| `marks = marks.sort()` | `marks` becomes `None`; later `len(marks)` raises `TypeError` |
| Removing items while looping over the same list | Items are skipped, silently |
| `average([])` without a check | `ZeroDivisionError` |

## Tests

17 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `StatsTest` | Total, average, an empty list, the median (odd and even, original untouched), best and worst, top, and band counts. |
| `RankingTest` | Best first, ties keep their order, above average, and everyone equal. |
| `CopyAndEditTest` | A curve returns a new list and caps at 100, in-place add and drop, an unknown name, and last three. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (17 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 14, the Coordinate Planner, uses tuples: small, fixed groups of values that cannot be changed once made.

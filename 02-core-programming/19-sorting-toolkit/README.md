# 19 · Sorting Toolkit

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `sorted` and `list.sort`, the `key=` function, `lambda`, sorting on several fields, `reverse`, functions as values, `map` / `filter` / `reduce`, `operator.itemgetter`, writing a sort by hand.

---

## The problem

Almost every program sorts something: students by marks, files by size, products by price, then by name when the prices tie. Python can sort anything, but it needs one thing from you: **what to compare**. You supply that as a small function, and because it is usually one short line, Python gives you `lambda` for writing it in place.

The Sorting Toolkit sorts a class register by one field and by several, sorts text without caring about capitals, passes functions into other functions, and then writes a bubble sort by hand so you can see what `sorted` saves you from.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-19.svg"><img alt="Flow of Program 19, Sorting Toolkit, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-19.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A librarian shelving books: you do not tell her where each book goes, you only tell her what to look at on the spine, and she arranges the lot. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | sorted is a stable Timsort that calls the key function once per item. A lambda is an anonymous single-expression function. Functions are first-class objects, so they can be passed, returned and stored. A tuple key sorts on several fields. |

<details>
<summary>Text version of the flow</summary>

1. **A list and a rule** (input): Six students, and key= saying which field to compare. (`main.py`)
2. **Write the rule as a function** (work): lambda r: r["marks"] is a nameless one-expression function. (`toolkit.py`)
3. **Python calls the rule on every item** (check): sorted computes each key once and orders the items by those keys. (`toolkit.py`)
4. **Combine rules with a tuple** (store): (-marks, name) sorts by marks high to low, then by name. (`toolkit.py`)
5. **A new sorted list** (result): The original is untouched. Ties keep their input order. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | A register of six students sorted six different ways. |
| 2 | [`src/toolkit.py`](src/toolkit.py) | Read the sort helpers first, then `apply_all`, then `bubble_sort`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_toolkit.py`](tests/test_toolkit.py) | Ties, empty lists, and a check that the input is not reordered. |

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
As entered:         ['Asha', 'bilal', 'Chitra', 'Dev', 'esha', 'Farid']
By name (default):  ['Asha', 'Chitra', 'Dev', 'Farid', 'bilal', 'esha']
By name, no case:   ['Asha', 'bilal', 'Chitra', 'Dev', 'esha', 'Farid']
By age:             ['Chitra', 'Asha', 'esha', 'Dev', 'bilal', 'Farid']
By marks, high first: ['Asha', 'Chitra', 'Farid', 'bilal', 'esha', 'Dev']
Marks, then name:   ['Asha', 'Chitra', 'Farid', 'bilal', 'esha', 'Dev']
Original unchanged: True

Sort with itemgetter: ['Chitra', 'Asha', 'esha', 'Dev', 'bilal', 'Farid']
Top three by marks: [('Asha', 92), ('Chitra', 92), ('Farid', 88)]

Plain sort:         ['Apple', 'Cherry', 'banana', 'fig', 'kiwi', 'pear']
Ignoring case:      ['Apple', 'banana', 'Cherry', 'fig', 'kiwi', 'pear']
Length, then alpha: ['fig', 'kiwi', 'pear', 'Apple', 'Cherry', 'banana']

A lambda is a function with no name: 42
Apply three functions to 'Python': [6, 'PYTHON', 'nohtyP']
compose(strip, upper)('  hi  '): 'HI'
Squares of evens in 1..10: [4, 16, 36, 64, 100]
Product of 1..5: 120

bubble_sort [5, 2, 9, 1, 7, 3] -> [1, 2, 3, 5, 7, 9]
with a key (descending by negating): [9, 7, 5, 3, 2, 1]
```

## What happens when you run it

1. `sorted(records, key=lambda r: r[field])` calls the lambda once for each record to get its sort value, then arranges the records by those values. The records themselves are not copied or changed.
2. `best_first_then_name` uses a tuple key: `(-92, "Asha")`. Tuples compare item by item, so marks decide first and the name only breaks ties. The minus sign makes bigger marks sort earlier.
3. `sort_words` uses `key=str.lower`, which compares `"apple"` and `"Banana"` as if both were lower case but leaves the words unchanged.
4. `compose(str.strip, str.upper)` returns a **new function**. Calling it runs `strip` and then `upper`.
5. `bubble_sort` walks along the list swapping neighbours that are in the wrong order. Each pass pushes the largest remaining item to the end.

## `sorted` or `.sort()`?

| | `sorted(x)` | `x.sort()` |
|---|---|---|
| Returns | a new list | `None` |
| Changes `x` | No | Yes, in place |
| Works on | any iterable (list, tuple, set, dict keys, string) | lists only |
| Accepts `key=` and `reverse=` | Yes | Yes |

## Every symbol, one by one

```python
lambda r: (-r["marks"], r["name"])
```

| Piece | Meaning |
|---|---|
| `lambda` | Start a small function with no name. |
| `r` | Its parameter. |
| `:` | Then comes the value it returns. There is no `return` keyword. |
| `(-r["marks"], r["name"])` | The value: a tuple. |

| Piece | Meaning |
|---|---|
| `key=f` | Sort by `f(item)`. Pass the function itself, without brackets. |
| `reverse=True` | Largest first. Ties still keep their input order. |
| `str.lower` | The `lower` method taken from the `str` type. Used as `key`, it is called as `str.lower(item)`. |
| `itemgetter("age")` | A ready-made function equal to `lambda r: r["age"]`. |
| `map(f, items)` | Apply `f` to every item. Lazy, so wrap it in `list(...)`. |
| `filter(f, items)` | Keep items for which `f(item)` is true. Also lazy. |
| `reduce(f, items, start)` | Fold the items into one value by calling `f(total, item)`. |

A sort is **stable**: items with equal keys keep the order they had before. That is why sorting by name first and then by marks works, and why `bubble_sort` here only swaps when the first is strictly greater.

## What changes if you change the code

| Change | What happens |
|---|---|
| Drop the minus in `best_first_then_name` | Lower marks come first. The tuple test fails. |
| `key=str.lower` to no key | `"Banana"` comes before `"apple"`, because capitals sort first. |
| `if key(...) > key(...)` to `>=` in `bubble_sort` | Equal items are swapped too, so the sort is no longer stable and the stability test fails. |
| Remove the `swapped` check | Still correct, but it keeps looping after the list is sorted. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `sorted([3, "two", 1])` | `TypeError: '<' not supported between instances of 'str' and 'int'` |
| `key=len()` | `TypeError: len() takes exactly one argument (0 given)` |
| `marks = marks.sort()` | `marks` becomes `None` (Program 13) |
| `lambda x: return x` | `SyntaxError` |
| A lambda that is three conditions long | It works, but give it a name with `def` |

## Tests

22 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `SortByTest` | By name, reverse, ties keep their order, input unchanged, two keys, `itemgetter`, a missing field, an empty list and top N. |
| `WordsTest` | Capitals first by default, case-blind sorting, and length then alphabet. |
| `FunctionsAsValuesTest` | `apply_all`, `compose`, `map` and `filter`, and `reduce` including the empty list. |
| `BubbleSortTest` | Sorts, agrees with `sorted` on many inputs, a key, input untouched and stable for equal keys. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (22 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 20, the Scope and Closures Lab, looks at where variables live, and how a function can carry some of them with it.

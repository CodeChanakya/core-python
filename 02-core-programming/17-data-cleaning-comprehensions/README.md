# 17 · Data Cleaning with Comprehensions

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: list, set and dict comprehensions, conditions inside a comprehension, `x if c else y` in the value, nested comprehensions, generator expressions, when a plain loop is clearer.

---

## The problem

Real data is messy. A sign-up form gives you names with stray spaces, ages typed as text, blank rows, and the same email in three different cases. Cleaning it usually means "go through the list, fix each item, keep the ones that are good". That pattern is so common that Python gave it a one-line form: the comprehension.

This program cleans a small, deliberately untidy set of sign-ups. Each step is written as a comprehension, and the notes show the same step as a loop so you can see they are one idea in two shapes. You also learn the rule that matters most: a comprehension is for building a collection, and when it stops fitting on one readable line, a loop is the better tool.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-17.svg"><img alt="Flow of Program 17, Data Cleaning with Comprehensions, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-17.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A kitchen sieve: pour in the mixed bag, let each item be fixed or rejected as it passes through, and catch the clean result below. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A comprehension is an expression that builds a list, set or dict from an iterable with an optional filter. Several for clauses nest left to right. Generator expressions are lazy and single-use. Use a loop when there is logic that does not fit one clear line. |

<details>
<summary>Text version of the flow</summary>

1. **Messy lists** (input): Names with spaces, ages as text, emails in mixed case. (`main.py`)
2. **Filter with if** (check): The if at the end of a comprehension keeps only the items that pass. (`cleaning.py`)
3. **Transform each item** (work): The expression at the front (strip, title, int, lower) fixes what is kept. (`cleaning.py`)
4. **Choose the brackets** (store): [ ] for a list, { } for a set or dict, ( ) for a generator. (`cleaning.py`)
5. **Clean lists, sets and dicts** (result): Tidy names, whole numbers and unique emails. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Messy sign-ups go in, tidy data comes out, step by step. |
| 2 | [`src/cleaning.py`](src/cleaning.py) | Each function is one comprehension. Read it next to its docstring. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_cleaning.py`](tests/test_cleaning.py) | Messy inputs, empty inputs, and checks that the input is not changed. |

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
Names: ['Asha Rao', 'Bilal', 'Chitra  Nair', 'Dev']
Same result as the loop: True
Initials: ['AR', 'B', 'CN', 'D']
Lengths: {'Asha Rao': 8, 'Bilal': 5, 'Chitra  Nair': 12, 'Dev': 3}

Ages: [34, 17, 21, 18, 9]
Adults: [34, 21, 18]
Labels: ['adult', 'minor', 'adult', 'adult', 'minor']
Any minor? True
Total age: 99

Emails: ['asha@mail.com', 'bilal@mail.com', 'dev@mail.com']
Raw count: 5 | clean count: 3

Squares of 1 to 5: [1, 4, 9, 16, 25]
Flatten: [1, 2, 3, 4, 5]
Transpose: [[1, 4], [2, 5], [3, 6]]

A generator is not a list: generator
Its values, once: [1, 4, 9]
Used up, so now: []
```

## What happens when you run it

1. `clean_names` looks at each raw name, skips it if `name.strip()` is empty (an empty string is false), and otherwise strips and capitalises it.
2. `to_ints` keeps only texts that are all digits after trimming. `"abc"`, `""` and `"-5"` are all dropped, because `"-5".isdigit()` is `False`.
3. `unique_emails` builds a **set**, so `"Asha@Mail.com "` and `"asha@mail.com"` become one entry once they are trimmed and lower-cased.
4. `main.py` ends by showing that a generator can be read only once.

## The shape of a comprehension

```python
[ expression  for item in iterable  if condition ]
#   what to    where items          which ones
#   keep       come from            to keep
```

The same thing as a loop:

```python
result = []
for item in iterable:
    if condition:
        result.append(expression)
```

| Brackets | Builds |
|---|---|
| `[x for x in xs]` | a list |
| `{x for x in xs}` | a set |
| `{k: v for k, v in pairs}` | a dict |
| `(x for x in xs)` | a generator (lazy, single use) |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `if` at the end | A **filter**: items that fail are skipped. |
| `A if test else B` at the front | A **choice** of value: every item is kept, but its value depends on the test. |
| `for a in x for b in a` | Two loops in one. The first `for` is the outer loop. |
| `sum(n for n in xs)` | A generator expression passed straight to a function; no extra brackets are needed. |
| `any(...)` and `all(...)` | True if any or all of the items are true. They stop as soon as the answer is known. |
| `.isdigit()` | True for text made only of the digits 0 to 9. |

Filter versus choice, side by side:

```python
[age for age in ages if age >= 18]                  # fewer items
["adult" if age >= 18 else "minor" for age in ages] # the same number of items
```

## What changes if you change the code

| Change | What happens |
|---|---|
| Move the `if` in `age_labels` to the end | It becomes a filter, and an `else` there is a `SyntaxError`. |
| `[ ]` to `( )` in `clean_names` | It returns a generator, and `==` against a list is `False`. |
| Remove `.strip()` inside the condition | A name of only spaces passes the check and becomes an empty string. |
| `{...}` to `[...]` in `unique_emails` | Repeats come back. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Using the variable after the comprehension | `NameError: name 'n' is not defined` |
| Printing a generator | `<generator object ...>` |
| `len(generator)` | `TypeError: object of type 'generator' has no len()` |
| Putting `else` after a filter `if` | `SyntaxError` |
| A comprehension that takes three lines and two ideas | It works, but a loop would be clearer |

## Tests

17 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ListCleaningTest` | Names, blanks only, equal to the loop version, bad text skipped, the limit included, labels, squares and initials. |
| `SetAndDictTest` | Emails lower-cased and de-duplicated; names mapped to lengths. |
| `NestedTest` | Flatten with an empty row, transpose, and transpose of nothing. |
| `GeneratorTest` | Total, any minor (including an empty list), a generator used up, and the input left alone. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 1, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (17 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 18, Reusable Tax Functions, takes the next step: giving a block of logic a name, parameters and a return value.

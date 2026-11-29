# 09 · Form Data Cleaner

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: converting between types with `int()`, `float()`, `str()` and `bool()`, truthiness, the traps of casting, catching `ValueError`, building a result and a list of problems.

---

## The problem

Everything that arrives from a form, a file, a command line or a web request arrives as text. The age `"29"` is not a number, `"yes"` is not a boolean, and `"3.5"` is not a whole number, whatever it looks like. Before a program can add, compare or decide, it has to convert.

The Form Data Cleaner takes a row of text fields (name, age, salary, newsletter) and turns each into the right type, or says exactly what is wrong with it. It collects every problem instead of stopping at the first, which is what a person filling in a form would want.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-09.svg"><img alt="Flow of Program 09, Form Data Cleaner, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-09.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A post-room clerk who opens every envelope: it all arrives as paper, and each item must be checked and filed as the right kind of thing. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Converters raise ValueError and the caller decides. bool() tests truthiness, not meaning, so a mapping table is the right tool. Validate after converting, and report all errors at once. |

<details>
<summary>Text version of the flow</summary>

1. **A row of text fields** (input): Name, age, salary and newsletter all arrive as strings, whatever they look like. (`main.py`)
2. **Convert each field** (work): int(), float() and a yes/no table turn text into a number or a boolean. (`form_cleaner.py`)
3. **Catch what cannot convert** (check): ValueError is caught per field, and a range check follows each good conversion. (`form_cleaner.py`)
4. **Collect values and problems** (store): Good fields go in one dict and every problem becomes one message in a list. (`form_cleaner.py`)
5. **Typed values and a problem list** (result): Row by row: OK, or the exact list of what to fix. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Casting traps first, then four form rows, two of them bad. |
| 2 | [`src/form_cleaner.py`](src/form_cleaner.py) | Four converters and one function that uses them all. Read `to_bool` carefully. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_form_cleaner.py`](tests/test_form_cleaner.py) | Every converter, with the strings that break it. |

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
Casting in action:
  int('42') + 1          = 43
  int(' 42 ')            = 42      (spaces are fine)
  float('3.5') + 1       = 4.5
  str(42) + '!'          = 42!
  int(3.99)              = 3        (cuts, does not round)
  round(3.99)            = 4
  round(2.5), round(3.5) = 2, 4   (halves go to the even one)
  int(True), float(7)    = 1, 7.0
  list('abc')            = ['a', 'b', 'c']

Truthiness: what bool() says
  bool(0       ) = False
  bool(1       ) = True
  bool(-1      ) = True
  bool(''      ) = False
  bool('no'    ) = True
  bool('False' ) = True
  bool(None    ) = False
  bool([]      ) = False
  bool([0]     ) = True
  bool(0.0     ) = False

Things that cannot be converted:
  int('3.5' ) -> ValueError: invalid literal for int() with base 10: '3.5'
  int(''    ) -> ValueError: invalid literal for int() with base 10: ''
  int('ten' ) -> ValueError: invalid literal for int() with base 10: 'ten'
  int('1,000') -> ValueError: invalid literal for int() with base 10: '1,000'

Form rows:
  Row 1: OK
    name       'Asha Verma'
    age        29
    salary     52000.5
    newsletter True
  Row 2: OK
    name       'Bilal'
    age        41
    salary     0.0
    newsletter False
  Row 3: 4 problem(s)
    ! name: it is empty
    ! age: 'twenty' is not a valid int
    ! salary: -5.0 is out of range
    ! newsletter: 'maybe' is not yes or no
  Row 4: 1 problem(s)
    name       'Chitra'
    salary     1000.0
    newsletter False
    ! age: '3.5' is not a valid int
```

## What happens when you run it

1. `traps()` prints conversions that work, ones that surprise, and the truthiness of ten values.
2. `clean_row` handles one row. The name is checked by hand. Age and salary share one loop that runs each field through its converter and a range check.
3. A `try` / `except ValueError` wraps each conversion. If the converter fails, a message is added to `problems` and the loop moves on with `continue`. Nothing crashes.
4. The newsletter field goes through `to_bool`, which has its own word lists.
5. The function returns two things, `values` and `problems`, as a pair. The caller unpacks them: `values, problems = clean_row(row)`.

## The casting functions

| Function | Does | Watch out for |
|---|---|---|
| `int(x)` | Text or float to a whole number | `int("3.5")` fails. `int(3.99)` cuts to `3`. |
| `float(x)` | Text or int to a float | Accepts `"nan"` and `"inf"`. |
| `str(x)` | Anything to text | Always works. |
| `bool(x)` | Anything to True or False | Every non-empty string is `True`. |
| `list(x)`, `tuple(x)`, `set(x)` | Any sequence to a collection | `list("abc")` is `['a', 'b', 'c']`. |
| `round(x)` | To the nearest whole number | Halves go to the even one: `round(2.5)` is `2`. |

Python converts by itself in a few safe places, called *implicit* casting: `1 + 2.5` is `3.5` because the int is widened to a float. It never converts text to a number or the other way for you. That is *explicit* casting, and it is your job.

### Truthiness: what counts as false

`0`, `0.0`, `""`, `[]`, `{}`, `set()`, `()` and `None` are false. Everything else is true. That is why `if items:` means "if the list has anything in it".

## Every symbol, one by one

```python
try:
    number = convert(row.get(field, ""))
except ValueError:
    problems.append(...)
    continue
```

| Piece | Meaning |
|---|---|
| `try:` | Attempt the lines below. |
| `except ValueError:` | If one of them raises that error, jump here instead of crashing. |
| `continue` | Skip the rest of this turn of the loop and start the next one. |
| `row.get(field, "")` | Like `row[field]`, but gives `""` instead of an error when the key is missing. |

```python
for field, convert, low, high in (("age", to_int, 0, 130), ("salary", to_float, 0, None)):
```

| Piece | Meaning |
|---|---|
| `("age", to_int, 0, 130)` | A tuple of four values. A function can be a value too, so `to_int` is passed without brackets. |
| `for a, b, c, d in ...` | Unpack each tuple into four names at once. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `bool(text)` in place of `to_bool` | Every non-empty answer is `True`, including "no". A test pins this. |
| Remove `continue` | The range check runs on a number that was never made, and crashes with `NameError` or checks the old value. |
| `except Exception:` in place of `except ValueError:` | It hides unrelated bugs, such as a typo in a name. Catch the narrowest error you can. |
| Add `"nope"` to `FALSE_WORDS` | `to_bool("nope")` is `False`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `int("3.5")` | `ValueError: invalid literal for int() with base 10: '3.5'` |
| `"29" + 1` | `TypeError: can only concatenate str (not "int") to str` |
| `bool("False")` | `True` |
| Catching every error with a bare `except:` | A typo is hidden, and Ctrl+C stops working |
| Converting without checking the range | `age = -5` passes as a valid whole number |

## Tests

22 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ToIntTest` | Plain, spaces, signs, underscores, a fraction, an empty string and words. |
| `ToFloatTest` | Decimals, scientific notation, whole numbers, and the refusal of nan, inf and words. |
| `ToBoolTest` | Every yes and no word, the trap in the built-in bool, and unknown words. |
| `CleanRowTest` | A good row, trimming, all four problems at once, good fields surviving a bad one, ranges, missing fields and the exact message. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (22 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 10, the ATM Menu Simulation, closes Phase 1: it reads real input, validates it, and repeats until the user says stop.

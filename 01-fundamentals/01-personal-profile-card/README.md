# 01 · Personal Profile Card

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the interpreter and the interactive prompt, `print()`, variables as names for values, a function that builds text.

---

## The problem

You want a program that introduces a person. It knows a few facts about them and prints those facts as a neat card in the terminal.

It is the smallest useful program in Python. Before you can build a bank or an online shop, you need to see one program go from a text file to something running, and to see how little stands in the way.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-01.svg"><img alt="Flow of Program 01, Personal Profile Card, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-01.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A name badge at a conference desk: you hand over a few facts, and a neat card comes back. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | There is no compile step: the interpreter turns source into bytecode in memory and runs it. Names are labels on objects, not boxes with types. |

<details>
<summary>Text version of the flow</summary>

1. **Give names to the facts** (input): Five facts get a name each: name, age, city, role and what is being learned. (`main.py`)
2. **Hand them to build_card** (work): The function turns each fact into text and lays out one labelled line per fact. (`profile_card.py`)
3. **Keep the layout steady** (check): Every label is padded to the same width, so the colons line up. (`profile_card.py`)
4. **print() writes the card** (work): print sends the finished text to the terminal, one line at a time. (`main.py`)
5. **A neat card on screen** (result): Nine lines between two borders, the same on every run. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The whole program in six lines. It gives names to five facts and prints the card. |
| 2 | [`src/profile_card.py`](src/profile_card.py) | The one function that builds the card. Read it after you have run the program once. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_profile_card.py`](tests/test_profile_card.py) | How a program checks itself. Do not worry about the syntax yet. |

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
==============================
  PERSONAL PROFILE
==============================
Name     : Priya Nair
Age      : 29
City     : Pune
Role     : QA engineer
Learning : Python
==============================
```

## What happens when you run it

```text
main.py  --python-->  bytecode in memory  --interpreter-->  text on screen
(you write this)      (made for you, not kept)               (the card)
```

1. `python3 src/main.py` starts the interpreter and gives it your file. There is no separate compile command to run.
2. The interpreter reads the file and checks the syntax of the whole file. If it finds a mistake, it stops and prints an error, and nothing runs.
3. It turns the code into bytecode in memory, then runs it from the top, one statement at a time.
4. `from profile_card import build_card` finds `profile_card.py` next to `main.py`, runs it once, and hands over the function.

When a module is imported, Python may also save its bytecode in a `__pycache__` folder to start faster next time. `run.sh` switches that off so the folder stays clean. You never need to read or edit those files.

### The interactive prompt

Type `python3` with nothing after it and you get a prompt where each line runs as soon as you press Enter:

```text
>>> name = "Priya Nair"
>>> name
'Priya Nair'
>>> 29 * 12
348
```

It is the fastest way to try an idea. A file is better once you want to run the same thing twice.

## Every symbol, one by one

The first line of `main.py` that stores something:

```python
name = "Priya Nair"
```

| Piece | Meaning |
|---|---|
| `name` | The *name* you chose. You use it later to get the value back. |
| `=` | Give the value on the right the name on the left. It does not mean "equals" here. |
| `"Priya Nair"` | A text value. The quotes show where it starts and ends and are not part of the text. |

There is no `;` at the end and no word saying what kind of value it is. A line ends where the line ends, and Python works out the kind from the value.

The line that prints:

```python
print(build_card(name, age, city, role, learning))
```

| Piece | Meaning |
|---|---|
| `print` | A function that writes to the terminal and then starts a new line. |
| `build_card(...)` | Our own function. It is called first, and what it returns goes into `print`. |
| `( ... )` | What goes in is written between the brackets, separated by commas. |

Inside `build_card`, one line of the card:

```python
f"Name     : {name}",
```

| Piece | Meaning |
|---|---|
| `f"..."` | An *f-string*. The `f` in front says that parts in braces are filled in. |
| `{name}` | Replaced by the value of `name`, turned into text. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Change `"Pune"` to `"Mumbai"` | The City line prints `Mumbai`. |
| Write `age = "29"` instead of `age = 29` | The card looks the same. The function turns the age into text either way. |
| Remove the closing `"` of a string | `SyntaxError`. Nothing runs. See `broken/missing_quote.py`. |
| Rename `name` to `fullname` on one line only | `NameError` when that line runs. See `broken/wrong_name.py`. |
| Change `WIDTH = 30` to `40` | The borders get wider. The test for the width still passes, because it reads `WIDTH` too. |

## What is in memory

Each variable name is a label that points at a value:

```text
main.py's names
+----------+----------------+
| name     | -> "Priya Nair"|
| age      | -> 29          |
| city     | -> "Pune"      |
+----------+----------------+
```

In Python, even a number is an object, and a name only points at it. That is why the same name can later point at a value of a different kind. Program 5 comes back to this.

## Common mistakes

| Mistake | What you see |
|---|---|
| A missing closing quote | `SyntaxError: unterminated string literal` |
| Misspelling a name | `NameError: name 'nane' is not defined` |
| Adding text and a number with `+` | `TypeError: can only concatenate str (not "int") to str` |
| Forgetting the brackets: `print "hi"` | `SyntaxError: Missing parentheses in call to 'print'` |
| Starting a line with spaces by accident | `IndentationError: unexpected indent` |

Try three of them yourself in [`broken/`](broken/README.md).

## Tests

7 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `CardShapeTest` | Nine lines, three equal borders, no trailing newline, and every colon in the same column. |
| `CardContentTest` | Each fact sits after its label, a number and the same number as text give the same card, and other values work. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (7 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 2, the Environment Doctor, checks that your Python installation is ready for everything that follows.

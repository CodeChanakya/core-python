# 03 · Welcome Banner Builder

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: scripts and the `__main__` guard, functions with parameters, default values, `print()` options `sep` and `end`, f-strings, comments and docstrings.

---

## The problem

A course, a shop and a command-line tool all start the same way: with a greeting. This program builds a welcome banner that fits any message, and greets a person in three languages.

The goal is not the banner. It is to meet the pieces every later script uses: a function with parameters, a default value, the lines `if __name__ == "__main__":`, and the options of `print()` that control what goes between and after things.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-03.svg"><img alt="Flow of Program 03, Welcome Banner Builder, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-03.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shop sign painter: give the words and the width, and a neat sign comes back with the words in the middle. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The __main__ guard makes the module importable without side effects, which is what lets the tests import banner.py. Defaults are evaluated once, at definition time. |

<details>
<summary>Text version of the flow</summary>

1. **main() starts the script** (input): The guard if __name__ == "__main__" runs main() only when the file is started directly. (`main.py`)
2. **make_banner builds the sign** (work): It widens the sign if the text is long, centres the text and adds two borders. (`banner.py`)
3. **greet picks the language** (check): A dictionary maps a language to a word. An unknown language falls back to English. (`banner.py`)
4. **print() with sep and end** (work): sep goes between values and end goes after them, so one print can finish a line another started. (`main.py`)
5. **Banner, greetings, countdown** (result): Fourteen lines, the same on every run. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The script. Note how little it does: it calls functions. |
| 2 | [`src/banner.py`](src/banner.py) | Three small functions. Read the docstring of each before the code. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_banner.py`](tests/test_banner.py) | Each test is a sentence about one function. |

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
****************************************
         Welcome to Core Python         
****************************************

Hello, Priya!
Namaste, Priya!
Hola, Priya!
Hello, Priya!

Starting in ... 3 ... 2 ... 1 ... Go!
5 4 3 2 1 Go!
```

## What happens when you run it

1. Python runs `main.py` from the top. The `import` line loads `banner.py`, runs it once (it only defines things) and brings in three functions.
2. `def main():` defines a function but does not run it.
3. The last two lines ask: "is this file the one that was started?" Python sets `__name__` to `"__main__"` for the started file and to the module's own name for an imported one. Here it is the started file, so `main()` runs.
4. `make_banner` widens the banner if needed, centres the text, and joins three lines with newlines. `print` writes that one string.
5. The loop `for language in (...)` calls `greet` four times. "klingon" is not in the dictionary, so it falls back to English.

The tests import `banner` and never run `main()`, because for them `__name__` is not `"__main__"`.

## Every symbol, one by one

```python
def make_banner(text, width=40, border="*"):
```

| Piece | Meaning |
|---|---|
| `def` | Starts a function. |
| `make_banner` | Its name. Python style is `lowercase_with_underscores`. |
| `text` | A *parameter*: a name that holds whatever the caller passes in. It has no default, so it is required. |
| `width=40` | A parameter with a *default*. A caller may leave it out. |
| `:` | Ends the line and opens the indented block that is the function's body. |

```python
width = max(width, len(text) + 4)
```

| Piece | Meaning |
|---|---|
| `len(text)` | How many characters are in the text. |
| `max(a, b)` | The bigger of the two. The banner is never narrower than the text plus a margin. |

```python
print("Starting in", 3, 2, 1, sep=" ... ", end=" ... ")
```

| Piece | Meaning |
|---|---|
| `sep=" ... "` | What goes *between* the values. The default is one space. |
| `end=" ... "` | What goes *after* the last value. The default is a newline, which is why each `print` starts a new line. |
| `sep=` and `end=` | *Keyword arguments*: given by name, so their order does not matter. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `make_banner("Hi", width=10)` | A banner ten wide with `Hi` in the middle. |
| `greet("Priya", "HINDI")` | Still `Namaste`, because `.lower()` is applied. |
| Remove `if __name__ == "__main__":` and call `main()` directly | The program still runs, but importing `main.py` from a test would also run it. |
| `print("a", "b", sep="")` | `ab` |
| Pass `width=` as a positional second value | `make_banner("Hi", 10)` works the same. Keyword arguments just read better. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Missing closing bracket | `SyntaxError: '(' was never closed`, pointing at the opening bracket |
| Calling a function without a required argument | `TypeError: greet() missing 1 required positional argument: 'name'` |
| `print` where `return` was meant | The value shows on screen, and the caller receives `None` |
| Wrong indentation in a function body | `IndentationError: expected an indented block after function definition` |
| Using a name before the `def` that creates it runs | `NameError` |

Try all three in [`broken/`](broken/README.md).

## Tests

12 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `BannerTest` | Three lines, border width, centring, a long message widening the banner, and a different border. |
| `GreetTest` | The default, the known languages, upper-case language names, and an unknown language. |
| `CountdownTest` | Three, one, and zero. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (12 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 4, the Syntax Checker, asks Python itself whether a piece of code is valid, and what is wrong with it if not.

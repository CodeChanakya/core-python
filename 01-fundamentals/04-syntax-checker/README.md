# 04 · Syntax Checker

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: statements and indentation, comments, line continuation, identifiers and keywords, `compile()`, reading an error message.

---

## The problem

Python has very little punctuation, which makes it easy to read and means that the few rules it has are strict. Spaces at the start of a line are part of the grammar. A missing colon is an error. A name cannot be a keyword.

The Syntax Checker feeds small pieces of code to Python's own parser and reports whether each one is valid, and if not, which kind of error it is and on which line. It also checks that a name follows the style Python programmers expect. By the end you can read most syntax errors without a search.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-04.svg"><img alt="Flow of Program 04, Syntax Checker, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-04.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A proofreader who reads a page for mistakes but does not do what it says: she marks the error and the line, nothing more. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | compile() with mode "exec" parses to bytecode without executing, and IndentationError is a subclass of SyntaxError. Messages vary by version, so only the type and line are asserted. |

<details>
<summary>Text version of the flow</summary>

1. **A snippet of source text** (input): Seven small pieces of code, some correct and some broken on purpose. (`main.py`)
2. **compile() reads it** (work): Python builds the program from the text, and stops at the first mistake. It never runs the code. (`syntax_check.py`)
3. **Name the kind of error** (check): SyntaxError or IndentationError, taken from the exception, with its line number. (`syntax_check.py`)
4. **Judge the names** (check): isidentifier, keyword.iskeyword and one pattern separate bad names from good ones. (`syntax_check.py`)
5. **A verdict per snippet and name** (result): Aligned columns of what Python says. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Seven snippets, each with the verdict Python gives. |
| 2 | [`src/syntax_check.py`](src/syntax_check.py) | How `compile()` is used to ask "is this valid?" without running the code. |
| 3 | [`expected-output.txt`](expected-output.txt) | The verdicts. |
| 4 | [`tests/test_syntax_check.py`](tests/test_syntax_check.py) | One test per kind of mistake. |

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
Is this code valid?
  a correct line                     ok
  missing colon                      SyntaxError at line 1
  not indented                       IndentationError at line 2
  too much indent                    IndentationError at line 2
  unclosed bracket                   SyntaxError at line 1
  a line continued with a backslash  ok
  a keyword as a name                SyntaxError at line 1

Is this a good name?
  'total_price'  ok
  'TotalPrice'   valid, but not snake_case
  '2fast'        not a valid name
  'for'          a reserved word
  '_hidden'      ok
  'total price'  not a valid name

Three statements on one line: 3 statements
One statement on three lines: 1 statement
```

## What happens when you run it

1. `main.py` loops over the snippets and calls `check_source` for each.
2. `compile(source, "<snippet>", "exec")` parses the text. The second argument is only a name used in error messages, because the text did not come from a file.
3. If the text is invalid, `compile` raises a `SyntaxError` (or its subtype `IndentationError`). The function catches it, and reports its class name and `error.lineno`.
4. If compile succeeds, nothing has been *run*. `1 / 0` is valid syntax, and so is `print(undefined_name)`. They only fail when they run. The tests prove this.

### The three things Python cares about on a line

| Rule | Example |
|---|---|
| A block starts after a colon and is indented | `if age >= 18:` then the next line indented by four spaces |
| The whole block uses the same indentation | Four spaces is the standard. Do not mix tabs and spaces. |
| A statement ends at the end of the line, unless a bracket is open or the line ends with `\` | `total = (1 +` newline `2)` is one statement |

## Every symbol, one by one

```python
try:
    compile(source, "<snippet>", "exec")
except SyntaxError as error:
    return f"{type(error).__name__} at line {error.lineno}"
return "ok"
```

| Piece | Meaning |
|---|---|
| `try:` | "Attempt this block." Program 23 covers it fully. |
| `except SyntaxError as error:` | "If it fails with a SyntaxError, run this block, and call the problem `error`." |
| `type(error).__name__` | The class name as text: `"SyntaxError"` or `"IndentationError"`. |
| `error.lineno` | The line the parser gave up on. |

```python
re.fullmatch(r"_?[a-z][a-z0-9_]*|_", name)
```

| Piece | Meaning |
|---|---|
| `r"..."` | A *raw* string: backslashes are kept as they are. Useful for patterns. |
| `_?` | An optional underscore at the start. |
| `[a-z][a-z0-9_]*` | A lower-case letter, then any number of lower-case letters, digits or underscores. |
| `\|_` | Or just a single underscore. |

Regular expressions have their own program (35). Here the pattern is only a convenient way to say "snake_case".

## What changes if you change the code

| Change | What happens |
|---|---|
| Use a tab in place of four spaces in one line of a block | `TabError` or `IndentationError`, depending on what else is in the block. |
| Add `# comment` to the end of any line | The verdict does not change. |
| Put a keyword in `NAMES` | `a reserved word`. |
| Check `"pass"` | `ok`: the word `pass` is a statement that does nothing. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Missing colon after `if`, `for`, `def`, `class` | `SyntaxError: expected ':'` |
| Block not indented | `IndentationError: expected an indented block after 'if' statement` |
| `=` instead of `==` in a condition | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` |
| A keyword as a name | `SyntaxError: invalid syntax` |
| Mixed tabs and spaces | `TabError: inconsistent use of tabs and spaces in indentation` |

The exact wording changes between versions. The kind of error and the line number are what to read first.

## Tests

20 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `CheckSourceTest` | A valid snippet, an empty one, each kind of error with its line, and the proof that code is checked but never run. |
| `CheckNameTest` | Snake case, a leading underscore, camel case, a digit first, a space, keywords and the empty name. |
| `CountStatementsTest` | Semicolons, one statement over many lines, a block, and comments. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (20 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 5, the Employee Salary Calculator, is about variables: what a name really is, how to change it, and how to keep a constant constant.

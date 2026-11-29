# 08 · Text Formatting Toolkit

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: strings as sequences, indexing and slicing, immutability, the common string methods, `join` and `split`, f-string format specs, comparing text.

---

## The problem

Most of what programs do with people is text: names to tidy, emails to hide, titles to turn into web addresses, receipts to line up. Python has no separate "character" type and no `StringBuilder`. A string is a sequence you can slice, search and rebuild, and it can never be changed in place.

The toolkit does six real jobs with text: a URL slug, a masked email, a properly capitalised name, a word count, a palindrome test and a receipt with aligned columns. Each one is a few lines, and each one teaches a slice or a method.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-08.svg"><img alt="Flow of Program 08, Text Formatting Toolkit, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-08.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A label-maker: you give it messy text and it gives back a tidy label, a web address, a hidden email or a receipt with every number lined up. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | str is an immutable sequence of Unicode code points, so every method returns a new object. The format mini-language ({x:>10}, {x:,}) is applied by format(), not by the f-string itself. |

<details>
<summary>Text version of the flow</summary>

1. **Raw text** (input): Titles, names, emails and shopping items, with odd spacing and punctuation. (`main.py`)
2. **Slice, split and join** (work): Slices pick parts, split breaks on spaces, join puts the pieces back together. (`text_tools.py`)
3. **Normalise the case and spaces** (check): strip, lower and a rebuilt capital letter make equal things look equal. (`text_tools.py`)
4. **Format with f-strings** (work): Width and alignment in the braces lay out columns: {label:<24}{amount:>10}. (`text_tools.py`)
5. **Clean text and a receipt** (result): Slugs, masked emails, names, counts and an aligned receipt. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | A tour of slicing and methods, then the six tools at work. |
| 2 | [`src/text_tools.py`](src/text_tools.py) | The six functions. Read `slugify` and `format_receipt` first. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_text_tools.py`](tests/test_text_tools.py) | Edge cases: empty text, odd spacing, names with apostrophes. |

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
word = 'Python'
  word[0]    = 'P'      the first character
  word[-1]   = 'n'      the last character
  word[1:4]  = 'yth'   from 1 up to, but not including, 4
  word[:2]   = 'Py'     the first two
  word[2:]   = 'thon'   everything from 2
  word[::2]  = 'Pto'    every second character
  word[::-1] = 'nohtyP'  reversed
  len(word)  = 6

text = '  Learn Python, one line at a time.  '
  strip()           'Learn Python, one line at a time.'
  lower()           'learn python, one line at a time.'
  replace('one', '1') 'Learn Python, 1 line at a time.'
  split(',')        ['Learn Python', ' one line at a time.']
  startswith('Learn') True
  find('Python')    8
  '-'.join(['a', 'b', 'c']) = 'a-b-c'
  'ab' * 3, 'a' + 'b'       = 'ababab', 'ab'

Slugs:
  'Hello, World!'                  -> 'hello-world'
  "  Python 3.12: What's New?  "   -> 'python-3-12-what-s-new'
  'Already-a-slug'                 -> 'already-a-slug'

Masked emails:
  priya.nair@example.com   -> p***@example.com
  a@b.in                   -> a***@b.in
  not-an-email             -> not-an-email

Names:
  '  aSHA   verma '      -> 'Asha Verma'
  "they're"              -> "They're"
  'MARY ANN smith'       -> 'Mary Ann Smith'
  for comparison, "they're".title() -> "They'Re"

Words and palindromes:
  word_count('  one  two\tthree\nfour ') = 4
  is_palindrome('A man, a plan, a canal: Panama') = True
  is_palindrome('Python') = False

A receipt:
  Notebook x3                 135.00
  Pen x10                     125.00
  Desk lamp x1              1,299.00
  ----------------------------------
  Total                     1,559.00
```

## What happens when you run it

1. `slicing_tour` shows that a string is a *sequence*: it has positions, counted from zero at the left and from `-1` at the right.
2. `methods_tour` calls the string methods you will use every day. Each returns a *new* string and leaves the old one alone.
3. `slugify` uses a regular expression to replace every run of non-letters with one dash. Program 35 covers regular expressions; here the one pattern `[^a-z0-9]+` just means "anything that is not a lower-case letter or digit".
4. `format_receipt` builds each line with a *nested* format spec: `{label:<{width - 10}}` pads the label to a width that is itself worked out.

## Slicing, in one picture

```text
 P   y   t   h   o   n
 0   1   2   3   4   5      positions from the left
-6  -5  -4  -3  -2  -1      positions from the right

word[1:4]   ->  yth        start at 1, stop before 4
word[:2]    ->  Py         from the start
word[2:]    ->  thon       to the end
word[::2]   ->  Pto        every second one
word[::-1]  ->  nohtyP     backwards
```

## The methods worth knowing

| Method | What it does |
|---|---|
| `strip()`, `lstrip()`, `rstrip()` | Remove white space (or given characters) from the ends |
| `lower()`, `upper()`, `title()`, `capitalize()` | Change case. `title()` has traps. |
| `split()`, `split(",")` | Cut into a list of pieces |
| `"-".join(pieces)` | Glue a list of strings together with a separator |
| `replace(old, new)` | Replace every occurrence |
| `find(x)`, `index(x)`, `x in text` | Look for text. `find` gives `-1` when missing, `index` raises an error |
| `startswith(x)`, `endswith(x)` | Test the ends |
| `isdigit()`, `isalpha()`, `isalnum()` | Test what kind of characters |
| `partition("@")` | Cut once into `(before, "@", after)` |

## Every symbol, one by one

```python
lines.append(f"{label:<{width - 10}}{_rupees(amount):>10}")
```

| Piece | Meaning |
|---|---|
| `{label:<24}` | Put `label` in 24 characters, left-aligned. |
| `{width - 10}` inside the spec | The width is worked out first, so the receipt can be any width. |
| `{...:>10}` | Right-align in 10 characters, for numbers. |
| `{x:,}` | Thousands separators, as in program 5. |
| `{x!r}` | The `repr` of `x`: text shown with its quotes. Good for spotting hidden spaces. |

```python
word[:1].upper() + word[1:].lower()
```

| Piece | Meaning |
|---|---|
| `word[:1]` | The first character, or an empty string for an empty word. It never fails. `word[0]` would. |
| `.upper()` | A capital. |
| `word[1:].lower()` | The rest, in lower case. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `slugify` with `[^a-z0-9]` (without `+`) | Two punctuation marks in a row give two dashes. |
| `clean_name` with `.title()` | `they're` becomes `They'Re`. A test pins the difference. |
| `mask_email` with `email.split("@")` | Fails with an error for text with no `@`. `partition` always returns three parts. |
| `format_receipt` with `{label:>...}` | Labels are pushed to the right. The receipt looks wrong, and the alignment tests fail. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `word[0] = "J"` | `TypeError: 'str' object does not support item assignment` |
| `name.strip()` without keeping it | The original is unchanged |
| `"5" + 5` | `TypeError`, as in program 6 |
| `word[6]` for a six-letter word | `IndexError: string index out of range` |
| `"a,b".split(",")` where a list was expected as text | A list, not text: `['a', 'b']` |
| `text.find("x")` used as `True` or `False` | `-1` is truthy, and `0` is falsy. Use `in`. |

## Tests

28 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `SlugifyTest` | Punctuation, spaces in a row, an existing slug, only punctuation, empty text, and an apostrophe. |
| `MaskEmailTest` | A normal address, a one-letter name, no @, and nothing before the @. |
| `CleanNameTest` | Mixed case, extra spaces, the `.title()` trap, several words, blank text, one letter. |
| `WordCountTest` | Tabs, newlines and runs of spaces, empty, only spaces. |
| `PalindromeTest` | A sentence, a non-palindrome, the empty text and digits. |
| `ReceiptTest` | Line count, equal widths, right alignment, the total, a custom width, and no items. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (28 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 9, the Form Data Cleaner, turns text from a form into real numbers and answers, and learns to say what went wrong.

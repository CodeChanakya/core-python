# 16 · Phone Book

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: dictionaries, `d[key]`, `get`, `setdefault`, `in`, `del` / `pop`, `items` / `keys` / `values`, looping over a dict, nested dicts, `sorted` on keys, counting with a dict.

---

## The problem

A list finds things by position: "the third one". People do not think that way. You want "Asha's number", not "item 3". A dictionary stores values under names (keys), so you ask for what you want and get it back at once.

The Phone Book adds, finds, renames and removes contacts, searches by part of a name, groups people by city, and counts how many contacts share a first letter. Along the way you meet the five things everyone trips on first: a missing key, `get`, changing a dict while looping, the order of keys, and what a dict can use as a key.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-16.svg"><img alt="Flow of Program 16, Phone Book, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-16.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A paper address book with tabs: you flip straight to the name you want instead of reading every page from the start. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A dict maps hashable keys to values with average constant-time lookup and keeps insertion order. get, setdefault and pop with a default avoid KeyError. Nested dicts model records; dict comprehensions and ** merge build new dicts. |

<details>
<summary>Text version of the flow</summary>

1. **Name, number and city** (input): Five contacts added one at a time. (`main.py`)
2. **Store under a key** (work): book[name] = {"number": ..., "city": ...} is a dictionary inside a dictionary. (`phonebook.py`)
3. **Look up safely** (check): in and get() tell you whether a key exists before you rely on it. (`phonebook.py`)
4. **Group and count** (store): setdefault builds lists per city and get(letter, 0) + 1 counts letters. (`phonebook.py`)
5. **Lookups, groups and counts** (result): Printed in sorted order so the output is repeatable. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | A short session with a phone book. |
| 2 | [`src/phonebook.py`](src/phonebook.py) | Eleven functions. Read `add_contact`, `find` and `by_city` first. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_phonebook.py`](tests/test_phonebook.py) | Missing keys, duplicates and the original left alone. |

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
Contacts: 5
Asha's entry: {'number': '98450 11111', 'city': 'Pune'}

find('Bilal'): 98450 22222
find('Zara'): None
'Dev' in book: True | 'dev' in book: False

Dev's new number: 98450 99999
After rename: ['Anilkumar', 'Asha', 'Bilal', 'Chitra', 'Dev']
Removed: {'number': '98450 22222', 'city': 'Delhi'}
Removing again gives: None

Search 'an': ['Anilkumar']
By city:
  Chennai ['Dev']
  Pune    ['Asha', 'Chitra']
  Unknown ['Anilkumar']
Letter counts: [('A', 2), ('C', 1), ('D', 1)]

Keys: ['Asha', 'Chitra', 'Dev', 'Anilkumar']
Numbers: ['98450 11111', '98450 33333', '98450 99999', '98450 55555']
Looping with items():
  Asha      98450 11111
  Chitra    98450 33333
  Dev       98450 99999
  Anilkumar 98450 55555

Merged size: 5 | Asha is now in Goa
```

## What happens when you run it

1. `add_contact(book, "Asha", ...)` stores a small dictionary under the key `"Asha"`. If the name is already a key, it raises `KeyError` so nothing is overwritten by mistake.
2. `find` uses `book.get(name)`, which returns `None` for a missing key instead of raising.
3. `rename` uses `pop`, which removes the old key and returns its value in one step, so the details move to the new name.
4. `by_city` loops over `book.items()`. `setdefault(city, [])` creates an empty list the first time a city is seen and returns the list either way, so `append` always has somewhere to go.
5. `merge` uses `{**first, **second}`: later keys replace earlier ones.

## Reading a dictionary

```python
book = {"Asha": {"number": "98450 11111", "city": "Pune"}}
book["Asha"]["city"]      # "Pune": first the contact, then the field
```

| Expression | Meaning |
|---|---|
| `book[key]` | The value, or `KeyError` if missing |
| `book.get(key)` | The value, or `None` |
| `book.get(key, default)` | The value, or `default` |
| `key in book` | `True` if the key exists (tests keys, not values) |
| `book.keys()`, `.values()`, `.items()` | Views of the keys, the values, and the (key, value) pairs |
| `len(book)` | The number of keys |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `{"a": 1, "b": 2}` | A dictionary with two key-value pairs. |
| `book[name] = x` | Add the key, or replace its value if it exists. |
| `del book[name]` | Remove a key (`KeyError` if missing). |
| `book.pop(name, None)` | Remove and return the value, or return `None` if missing. |
| `book.setdefault(k, v)` | Return `book[k]`; if the key is missing, store `v` first. |
| `for name, details in book.items():` | Unpack each pair as you loop. |
| `{**a, **b}` | A new dict holding both; `b` wins on clashes. |
| `{k: f(v) for k, v in d.items()}` | A dict comprehension. |
| `sorted(book)` | The keys in order, as a list. |

Dictionaries remember the order in which keys were added (guaranteed since Python 3.7). Two dicts with the same pairs are still equal if the order differs.

## What changes if you change the code

| Change | What happens |
|---|---|
| `book.get(name)` to `book[name]` in `find` | A missing name raises `KeyError` instead of returning `None`. |
| Remove the `if name in book` check in `add_contact` | A repeated name silently replaces the old contact. |
| `setdefault(city, [])` to `groups[city] = []` | Every contact wipes the earlier ones in the same city. |
| `pop(name, None)` to `pop(name)` | Removing a missing name raises `KeyError`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `book["Bilal"]` for a missing key | `KeyError: 'Bilal'` |
| Deleting while looping | `RuntimeError: dictionary changed size during iteration` |
| A list as a key | `TypeError: unhashable type: 'list'` |
| Testing `"98450" in book` to search numbers | Only keys are tested, so this is `False` |
| `book.add(...)` | `AttributeError`: dictionaries have no `add`; assign with `book[key] = value` |

## Tests

18 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `BasicsTest` | Add and find, a missing name, default city, duplicate refused, case sensitivity and update. |
| `EditTest` | Rename keeps details, rename clashes and misses, remove returns the contact or `None`. |
| `QueryTest` | Search with case ignored, no match, grouping by city, letter counts, merge and numbers only. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (18 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 17, Data Cleaning with Comprehensions, turns four-line loops into one-line expressions without losing clarity.

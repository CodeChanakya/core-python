# 33 · Word Frequency Analyzer

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `Counter`, `defaultdict`, `deque`, `namedtuple`, `itertools.groupby`, `islice`, `chain`, `pairwise`, `zip_longest`, `combinations`, sorting with several keys.

---

## The problem

Counting things is half of everyday programming: words in a text, errors per module, visits per page. You can do it with a plain dictionary and an `if key in d` check, but the standard library already has tools made for it. `collections` has containers for counting, grouping and queues. `itertools` has building blocks for looping over data without writing the loops by hand.

The Word Frequency Analyzer reads a fixed paragraph and answers: which words are most common, which letters start the most words, which word pairs go together, and what the last few words were. The same questions are answered the long way in the tests, so you can see what each tool saves.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-33.svg"><img alt="Flow of Program 33, Word Frequency Analyzer, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-33.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | Sorting a bag of mixed coins: you drop each coin into the tray for its kind, and at the end the height of each pile is the answer. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Counter is a dict subclass for multisets with arithmetic and & | operators; defaultdict calls a factory for missing keys; deque(maxlen) gives O(1) appends and a bounded window; itertools functions are lazy iterators, so they are single-pass and compose without building lists. |

<details>
<summary>Text version of the flow</summary>

1. **A paragraph of text** (input): One string, written into main.py so every run is identical. (`main.py`)
2. **Split into words** (work): A regular expression keeps lower-case letters and apostrophes only. (`analyzer.py`)
3. **Skip stop words** (check): Small words such as the and of are ignored when asked. (`analyzer.py`)
4. **Count and group** (store): Counter, defaultdict, deque and groupby keep the totals and groups. (`analyzer.py`)
5. **Sorted answers** (result): Ties are broken alphabetically, so the output never varies. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Runs every question on one small text. |
| 2 | [`src/analyzer.py`](src/analyzer.py) | Each function uses one tool. Read the comment beside it. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_analyzer.py`](tests/test_analyzer.py) | Each tool is compared with a hand-written loop. |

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
Text: The cat sat on the mat. The cat saw a dog, and the dog saw the cat. A dog is a friend. The mat is warm, and the cat is happy.

1. The most common words (stop words skipped)
   cat    4  ####
   dog    3  ###
   mat    2  ##
   saw    2  ##
   with stop words: [('the', 7), ('cat', 4), ('a', 3)]

2. Counting by hand gives the same numbers
   cat: 4 | dog: 3 | missing word: 0

3. Grouping
   by first letter: {'a': ['a', 'and'], 'c': ['cat'], 'd': ['dog'], 'f': ['friend'], 'h': ['happy'], 'i': ['is'], 'm': ['mat'], 'o': ['on'], 's': ['sat', 'saw'], 't': ['the'], 'w': ['warm']}
   by length      : {1: ['a'], 2: ['is', 'on'], 3: ['and', 'cat', 'dog', 'mat', 'sat', 'saw', 'the'], 4: ['warm'], 5: ['happy'], 6: ['friend']}

4. Pairs of neighbouring words
   the cat    4
   a dog      2
   and the    2
   the mat    2

5. Slices of the stream
   first 3: ['the', 'cat', 'sat']
   last 3 : ['cat', 'is', 'happy']
   unique in order: ['the', 'cat', 'sat', 'on', 'mat', 'saw', 'a', 'dog', 'and', 'is', 'friend', 'warm', 'happy']

6. Two texts together
   shared words: [('and', 1), ('cat', 1), ('dog', 1), ('the', 2)]
   zip_longest : [(3, 4), (3, 4), (5, 0)]
   combinations: [('red', 'green'), ('red', 'blue'), ('red', 'pink'), ('green', 'blue'), ('green', 'pink'), ('blue', 'pink')]

7. More tools
   flatten_sentences: 31 words in 3 sentences
   top 3 letters    : [('a', 16), ('t', 14), ('e', 8)]
   running counts   : [1, 2, 3, 4]
```

## What happens when you run it

1. `words()` lower-cases the text and uses a regular expression to keep only letters and apostrophes. Punctuation and numbers disappear.
2. `most_common` builds a `Counter`, which is a dictionary that counts. It sorts the pairs by count (highest first), then alphabetically. The second sort key matters: without it, equal counts could appear in a different order.
3. `group_by_first_letter` uses `defaultdict(set)`. A letter that has not been seen yet starts as an empty set, so the loop needs no `if` check.
4. `group_by_length` sorts by `(length, word)` first, because `groupby` only joins **neighbours**.
5. `word_pairs` calls `itertools.pairwise`, which turns `a b c d` into `(a,b) (b,c) (c,d)`, and counts the pairs.
6. `last_words` uses `deque(maxlen=3)`. Each `append` past three items quietly drops the oldest one.
7. `common_between` uses `Counter & Counter`, which keeps the smaller count of each shared word.

## Counting the long way and the short way

```python
counts = {}                          # by hand
for word in words:
    counts[word] = counts.get(word, 0) + 1

counts = Counter(words)              # with Counter: the same result
```

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `Counter(items)` | A dictionary of item to count. Missing items count as 0. |
| `counter.most_common(n)` | The n biggest counts. Ties keep the order the items were first seen. |
| `Counter & Counter` | Keep the smaller count of each shared item. |
| `defaultdict(set)` | A dictionary that builds `set()` for any missing key. |
| `deque(maxlen=n)` | A queue that holds at most `n` items and drops the oldest. |
| `namedtuple("Entry", [...])` | A tuple whose items can also be read by name. |
| `itertools.groupby(data, key)` | Joins neighbouring items with the same key. Sort first. |
| `itertools.pairwise(data)` | Overlapping pairs. Python 3.10 or newer. |
| `itertools.islice(data, n)` | The first `n` items of any iterable. |
| `itertools.chain.from_iterable(x)` | Join many iterables into one stream. |
| `itertools.zip_longest(a, b, fillvalue=0)` | Pair two iterables and pad the shorter. |
| `itertools.combinations(data, 2)` | Every unordered choice of 2. |
| `itertools.accumulate(data)` | Running totals. |
| `dict.fromkeys(data)` | Unique items in the order first seen. |
| `key=lambda p: (-p[1], p[0])` | Sort by count descending, then word ascending. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Drop the alphabetical part of the sort key | Tied words may come out in a different order after a change elsewhere. The tie test fails. |
| Remove `sorted(...)` in `group_by_length` | Words of the same length are split into several groups. |
| Remove `maxlen` from the `deque` | It keeps every word, so `last_words` returns the whole text. |
| Change `STOP_WORDS` | `most_common` results change; the text itself does not. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `counts[word] += 1` on a new key | `KeyError` |
| `groupby` without sorting | The same key appears in several groups |
| Reading an iterator twice | The second pass is empty |
| Relying on `most_common` order for ties | Output order depends on insertion order |
| Treating `dict.fromkeys` as a set | Values are `None`; only the keys matter |

## Tests

23 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `WordsTest` | Lower-casing, punctuation, apostrophes and empty text. |
| `CountingTest` | Most common words, stop words, ties, short data, `Counter` against a hand-written loop, named entries and empty text. |
| `GroupingTest` | Grouping by first letter and by length, and why `groupby` needs sorting. |
| `StreamTest` | Pairs, last and first words, unique order, shared counts, `zip_longest`, combinations, chaining and the letter histogram. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (23 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 34, the Appointment Planner, works with dates, times and file paths using `datetime` and `pathlib`.

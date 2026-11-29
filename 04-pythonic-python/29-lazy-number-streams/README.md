# 29 · Lazy Number Streams

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the iterator protocol (`__iter__`, `__next__`), `StopIteration`, generator functions and `yield`, generator expressions, `yield from`, infinite streams, `send`, why generators are single-use.

---

## The problem

Suppose you want the first ten primes, or the lines of a file as big as your disk. Building a whole list first wastes memory, and for an endless sequence it is impossible. A **generator** produces one value at a time, only when asked, and pauses in between. Nothing is calculated until someone needs it, which is why it is called lazy.

This program builds streams of numbers: counting, Fibonacci, primes, running totals and chunks. It then chains them into a pipeline where each stage pulls from the one before. Behind it all is one small protocol, the iterator, which is what every `for` loop in Python already uses.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-29.svg"><img alt="Flow of Program 29, Lazy Number Streams, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-29.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A conveyor belt that moves only when you press the button: each press delivers one item, nothing is made in advance, and an empty belt just stops. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A generator function returns an iterator that implements __next__ by resuming the frame until the next yield; ending raises StopIteration. Pipelines of generators run in constant memory and evaluate on demand. send() turns a generator into a coroutine-like consumer. |

<details>
<summary>Text version of the flow</summary>

1. **A request for the next value** (input): A for loop, next() or take() asks for one value at a time. (`main.py`)
2. **The generator runs to the next yield** (work): The function body resumes where it paused and runs until it hits yield. (`streams.py`)
3. **It pauses and remembers** (store): Local variables like a, b in fibonacci are kept between requests. (`streams.py`)
4. **Stages pull from each other** (check): squares pulls from count_from, only pulls from squares, and take pulls from only. (`streams.py`)
5. **A value, or StopIteration** (result): When the function ends, Python raises StopIteration and the loop stops quietly. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Streams used one at a time, then chained into a pipeline. |
| 2 | [`src/streams.py`](src/streams.py) | Read `Countdown` (the manual way), then the same idea as generators. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_streams.py`](tests/test_streams.py) | Includes tests for laziness: nothing runs until you ask. |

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
A hand-written iterator: [5, 4, 3, 2, 1]
The same as a generator: [5, 4, 3, 2, 1]
A generator is not a list: generator
next() asks for one value: 3 2 1
a fourth next() raises StopIteration: the stream is finished

Endless streams, taken a few at a time
   count_from(10, 5): [10, 15, 20, 25, 30]
   fibonacci()      : [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
   primes()         : [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

A pipeline: naturals -> squares -> odd ones -> first five
    [1, 9, 25, 49, 81]
   running totals of 1 to 6: [1, 3, 6, 10, 15, 21]
   chunks of 3 from 1 to 8 : [[1, 2, 3], [4, 5, 6], [7, 8]]
   flatten                 : [1, 2, 3, 4, 5]

Laziness: values are produced only when asked for
   created the stream; log so far: []
   take(3): [1, 2, 3] | log: [1, 2, 3]

A stream can be used only once
   first pass : [1, 4, 9]
   second pass: []
   A list can be used again: True

send(): a generator that receives values
    [10.0, 15.0, 30.0]
```

## What happens when you run it

1. `list(Countdown(5))` calls `iter()` on the object (which returns itself), then calls `__next__` repeatedly. When `__next__` raises `StopIteration`, `list` stops. This is exactly what a `for` loop does.
2. `countdown(5)` does the same job with far less code. Calling it does **not** run the body. It returns a generator object. The body starts on the first `next()`, runs to `yield`, hands out the value and pauses.
3. `take(5, count_from(10, 5))` asks the endless stream for five values and then stops asking. The stream is never "finished", it is just not asked again.
4. In the pipeline, `take` asks `only`, which asks `squares`, which asks `count_from`. Each value passes through the whole chain before the next is requested, so no list is ever built.
5. `noisy` records each value as it is produced. Before the first request the log is empty, and after `take(3, ...)` it holds exactly 1, 2 and 3: nothing was calculated early.

## Iterable, iterator, generator

| Word | What it is | Example |
|---|---|---|
| **Iterable** | Something you can loop over. It has `__iter__`. | a list, a string, a dict, a file |
| **Iterator** | An object that hands out one value per `next()` and remembers its place. | `iter([1, 2, 3])` |
| **Generator** | An iterator written as a function with `yield`. | `def countdown(n): ... yield ...` |

Every generator is an iterator, and every iterator is iterable, but a list is only iterable.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `yield value` | Give `value` to the caller and pause here. The next request resumes on the next line. |
| `return` in a generator | End the stream. Python then raises `StopIteration` for the caller. |
| `next(gen)` | Ask for the next value. |
| `next(gen, default)` | The same, but give `default` instead of raising at the end. |
| `iter(x)` | Get an iterator from an iterable. |
| `(n * n for n in xs)` | A generator expression: a comprehension with round brackets, lazy and single-use. |
| `yield from other` | Give every value of `other`, one at a time, as if you had yielded them yourself. |
| `value = yield result` | Give out `result`, then **receive** whatever the caller passes to `send()`. |
| `gen.send(x)` | Resume the generator and make the waiting `yield` evaluate to `x`. |
| `raise StopIteration` in `__next__` | "No more values". Never raise it by hand inside a generator. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `yield` to `return` in `countdown` | It becomes an ordinary function. `list(countdown(3))` fails. |
| Make `count_from` build a list instead | It never finishes, because the list would be endless. |
| Remove `break` in `take` | An endless stream never ends: the program hangs until you press Ctrl+C. |
| Call `list(stream)` twice on one generator | The second result is empty. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Reading a generator twice | An empty result, no error |
| `next([1, 2, 3])` | `TypeError: 'list' object is not an iterator` |
| `list(count_from())` | The program never ends and eats memory. Use `take`. |
| Forgetting to call `next()` before `send(value)` | `TypeError: can't send non-None value to a just-started generator` |
| `len(generator)` | `TypeError: object of type 'generator' has no len()` |

## Tests

25 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `IteratorTest` | The hand-written iterator, an empty countdown, equal results, `StopIteration`, `next` with a default and a list that is not an iterator. |
| `StreamTest` | Counting up and down, Fibonacci, primes, `take` of zero and of too many, and a stream that continues where it stopped. |
| `PipelineTest` | Squares, a filter, a three-stage pipeline, running totals, chunks, a bad chunk size and flatten. |
| `LazinessTest` | Nothing runs until asked, `take` asks for exactly enough, one pass only, a generator expression and `send`. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (25 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 30, Timing and Logging Decorators, wraps a function inside another function to add behaviour without editing it.

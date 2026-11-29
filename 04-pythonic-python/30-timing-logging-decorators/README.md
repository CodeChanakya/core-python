# 30 · Timing and Logging Decorators

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: functions as values, wrapper functions, `*args` / `**kwargs` pass-through, `@decorator` syntax, decorators with arguments, `functools.wraps`, stacking decorators, memoising with a dict and with `functools.lru_cache`.

---

## The problem

You want to know how long a function takes, log every call to it, retry it when it fails, or remember its answers. You could paste the same lines into each function, but then the real work gets lost in the extras, and one forgotten line hides a bug. A **decorator** wraps a function in another function, so the extras live in one place and the original stays clean.

This program writes five decorators: one that times, one that logs, one that retries, one that remembers results, and one that checks arguments. They are built from ideas you already have (functions as values from Program 19, closures from Program 20). To keep every run identical, the clock is passed in, so the tests and the program use a fake clock instead of the real time.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-30.svg"><img alt="Flow of Program 30, Timing and Logging Decorators, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-30.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | Gift wrapping: the present inside stays exactly as it was, and the wrapper adds something around it, so anyone who opens the box still finds the same present. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A decorator is a callable that takes a function and returns a replacement, usually a closure over the original. functools.wraps copies metadata and sets __wrapped__. Decorators with arguments add a factory layer. Stacked decorators apply bottom-up and run outside-in. |

<details>
<summary>Text version of the flow</summary>

1. **A function and @decorator above it** (input): @timed(...) above def add is the same as add = timed(...)(add). (`main.py`)
2. **The decorator builds a wrapper** (work): The wrapper takes *args and **kwargs so that it fits any function. (`decorators.py`)
3. **The wrapper adds its behaviour** (check): Read a clock, write a log line, retry, check an argument or look in a cache. (`decorators.py`)
4. **The original is still called** (store): function(*args, **kwargs) runs the real work and its result is returned. (`decorators.py`)
5. **The same call, with extras** (result): add(2, 3) still gives 5, plus a timing line, a log entry or a cached answer. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Decorates a few small functions and shows what each decorator records. |
| 2 | [`src/decorators.py`](src/decorators.py) | Read `timed` first: it shows the three-layer shape every decorator with arguments has. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_decorators.py`](tests/test_decorators.py) | Each decorator is tested for what it adds, and for what it must not change. |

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
1. Timing, with a fake clock that moves 0.5 seconds per reading
   add(2, 3) = 5
   report   : ['add took 0.50s']
   name and docstring survive: add | Add two numbers.

2. Logging every call
    divide(10, 4) -> 2.5
    divide(a=9, b=3) -> 3.0
    divide(1, 0) raised ZeroDivisionError: division by zero

3. Retrying a flaky function
   result: connected after 3 attempts
   a function that never succeeds: error raised after 3 more attempts

4. Remembering answers
   squares: [16, 16, 16, 25, 25]
   slow_square really ran 2 times; cached keys: [(4,), (5,)]

   fib(60) = 1548008755920 (instant, because each value is computed once)
   functools.lru_cache says: CacheInfo(hits=1, misses=2, maxsize=None, currsize=2)

5. Checking arguments, and stacking
   area(3, 4) = 12
   refused: area: arguments must be positive, got -1
   stacked, the outer one logs what the inner one raises: ['volume(2, 3, 4) -> 24', 'volume(2, 0, 4) raised ValueError: volume: arguments must be positive, got 0']

6. Why functools.wraps matters
   without wraps: wrapper | None
   with wraps   : add | Add two numbers.
   the original is still reachable: 11
```

## What happens when you run it

1. `@d.timed(clock=..., report=...)` above `def add` first **calls** `timed(...)`, which returns `decorator`. Then Python calls `decorator(add)`, and the name `add` is rebound to the `wrapper` that comes back.
2. Calling `add(2, 3)` now runs `wrapper(2, 3)`. It reads the clock, calls the **original** `add`, reads the clock again, reports the difference and returns the original answer.
3. `FakeClock(0.5)` moves by half a second on every reading. Two readings are 0.5 apart, so the report is always `add took 0.50s`. A real `time.perf_counter` would give a different number every run.
4. `retry` calls the function in a loop. On the last attempt the `except` branch re-raises with a bare `raise`, so the caller sees the real error.
5. `memoize` keeps a dict of `{arguments: answer}`. The second call with the same arguments is a dictionary lookup, which is why `fib(60)` returns at once instead of making billions of calls.

## The two shapes

Without arguments (`@memoize`, `@count_calls`):

```python
def decorator(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        ...                              # before
        result = function(*args, **kwargs)
        ...                              # after
        return result
    return wrapper
```

With arguments (`@retry(times=3)`): one more layer on the outside.

```python
def retry(times=3):                      # called first, with the arguments
    def decorator(function):             # called second, with the function
        def wrapper(*args, **kwargs):    # called every time the function is used
            ...
        return wrapper
    return decorator
```

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `@name` above `def f` | The same as writing `f = name(f)` after the function. |
| `@name(args)` above `def f` | The same as `f = name(args)(f)`. |
| `*args, **kwargs` | Collect any positional and keyword arguments, so the wrapper fits any function. |
| `function(*args, **kwargs)` | Pass them all on, unchanged. |
| `@functools.wraps(function)` | Copies `__name__`, `__doc__` and others onto the wrapper, and sets `__wrapped__`. |
| `wrapper.calls = 0` | Functions can carry attributes. This is how `count_calls` and `memoize` expose their state. |
| `raise` on its own, inside `except` | Raise the same error again after you have logged it. |
| `functools.lru_cache(maxsize=None)` | The standard library's memoiser, with `cache_info()` and `cache_clear()`. Use it in real code. |
| `f.__wrapped__` | The original function underneath the decorators. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `return result` from `timed` | Every decorated function now returns `None`. The result test fails. |
| Remove `@functools.wraps` | The name becomes `wrapper`, the docstring vanishes, and the log line says `wrapper took ...`. |
| Swap the two stacked decorators | `logged` on the inside would not see the `ValueError` raised outside it, so the log changes. |
| Memoize a function that reads the time or a file | It returns stale answers: the result depends on more than the arguments. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Forgetting `return` in the wrapper | `None` from every call |
| No `functools.wraps` | Names and docstrings are lost, `help()` shows the wrapper |
| `@retry` instead of `@retry()` | A `TypeError`. Here at once, because `retry` checks `times`; in `broken/forgot_the_brackets.py` at the first call: `... takes 1 positional argument but 2 were given` |
| A wrapper that accepts only `(x)` | `TypeError` for any function with other parameters. Use `*args, **kwargs`. |
| Memoizing with a list argument | `TypeError: unhashable type: 'list'` |

## Tests

24 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `TimedTest` | The report and the result, keyword arguments, name and docstring kept, the original reachable and errors still propagating. |
| `LoggedTest` | Successes and failures recorded in order, and two functions sharing one log. |
| `RetryTest` | Success after failures, giving up, an error not on the list, the first call working, zero attempts and the missing-brackets mistake. |
| `CacheAndCountTest` | One run per argument, a visible cache, fast recursion, separate caches and call counting. |
| `ValidationAndStackingTest` | Positive arguments, text left alone, keyword arguments, stacking order and the cost of skipping `wraps`. |
| `FakeClockTest` | The fake clock steps by a fixed amount. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (24 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 31, the Resource Manager, uses `with` to make sure something is always cleaned up, even when an error interrupts the work.

# 31 · Resource Manager

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the `with` statement, `__enter__` and `__exit__`, what happens when an error occurs inside `with`, `@contextmanager`, `contextlib.suppress`, `redirect_stdout`, `ExitStack`, commit and rollback, safe file replacement.

---

## The problem

Some things must be given back: a file must be closed, a lock released, a connection returned, a half-written change undone. The usual way to forget is an error in the middle: the code after it never runs, so the cleanup never happens. `with` is Python's promise that the cleanup runs **no matter how** the block ends.

The Resource Manager builds that promise four ways: a class with `__enter__` and `__exit__`, a generator with `@contextmanager`, a transaction that undoes its changes when something fails, and a safe file writer that never leaves a half-written file behind. Each is tested with an error thrown into the middle on purpose.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-31.svg"><img alt="Flow of Program 31, Resource Manager, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-31.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | Borrowing a library book with a due-date stamp: you take it out, read it, and however your afternoon goes, the book goes back to the shelf before the library closes. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The with statement calls __enter__, runs the body, then __exit__(type, value, tb) in every case, including exceptions and early returns. A truthy return suppresses the exception. contextlib.contextmanager turns a generator with one yield into a manager; ExitStack composes several. |

<details>
<summary>Text version of the flow</summary>

1. **with manager as value:** (input): Python calls the manager's __enter__ and gives its result to as. (`main.py`)
2. **Run the block** (work): Your code uses the resource: write, query, hold a connection. (`main.py`)
3. **An error may happen here** (check): Python catches it, but does not drop it yet. (`resources.py`)
4. **__exit__ always runs** (store): It receives the error (or None), cleans up, and decides whether the error continues. (`resources.py`)
5. **Cleaned up, error still visible** (result): The resource is released, and the error reaches the caller unless __exit__ returned True. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Uses each manager, once normally and once with an error inside. |
| 2 | [`src/resources.py`](src/resources.py) | Read `ManagedResource`, then the same idea with `@contextmanager`, then `Transaction`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_resources.py`](tests/test_resources.py) | Every manager is checked on the happy path and on the failure path. |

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
1. A class-based manager
   normal   : ['open db', 'using db', 'close db']
   an error : ['open db', 'close db (after ValueError)'] (and the error still reached us)
   swallowed: ['open db', 'close db (after ValueError)'] (returning True from __exit__ hides the error)

2. The generator way, with the same result
   ['open file', 'using file', 'close file', 'open file', 'close file']

3. Timing a block with a fake clock
   elapsed: [2.5]

4. Commit or roll back
   after a good block : {'balance': 70, 'log': 1}
   the error was     : insufficient funds
   after a failed block: {'balance': 70, 'log': 1} (unchanged)

5. A pool that always gets its connection back
   holding 1 and 2 | free: []
   a third request fails: no free connections
   after the blocks, free: [2, 1] | in use: []
   after a crash,   free: [1, 2] | in use: []

6. Writing a file that is never half-written
   after a good write: 'version 1\n'
   after a failed write: 'version 1\n' | leftover files: ['report.txt']

7. Standard library helpers
   ignoring(ZeroDivisionError): carried on
   captured output: 'hello there\n'
   ExitStack: ['open a', 'open b', 'open c', 'working with 3', 'close c', 'close b', 'close a']
```

## What happens when you run it

1. `with ManagedResource("db", events) as res:` calls `__enter__`, which records "open db" and returns `self`. That return value becomes `res`.
2. The block runs. If it finishes normally, Python calls `__exit__(None, None, None)`.
3. If the block raises, Python calls `__exit__(ValueError, the_error, the_traceback)` **before** the error moves on. The method records the close, and its return value decides the error's fate: `False` lets it continue, `True` hides it.
4. `Transaction.__enter__` stores a copy of the dict. If the block fails, `__exit__` puts that copy back. If it succeeds, the copy is simply dropped. That is **commit** and **rollback** in a dozen lines.
5. `safe_write` writes into `report.txt.tmp`. Only after the block finishes does `os.replace` swap it in as `report.txt`, in one step. If the block raises, the `finally` deletes the temporary file, and the old report is untouched.
6. `Pool.acquire` hands out a connection and puts it back in `finally`, so a crash cannot leak one.

## Two ways to write a manager

```python
class Manager:                          # the class way
    def __enter__(self): ...            # set up, return the value for `as`
    def __exit__(self, t, e, tb): ...   # clean up; return True to hide the error

@contextlib.contextmanager              # the generator way
def manager():
    ...                                 # set up
    try:
        yield value                     # the block runs here
    finally:
        ...                             # clean up
```

The generator way is shorter. The class way is clearer when the manager has state or several methods.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `with a as b:` | Call `a.__enter__()`, bind the result to `b`, run the block, then call `a.__exit__(...)`. |
| `with a, b:` | Two managers. `b` is cleaned up before `a`. |
| `__exit__(self, error_type, error, traceback)` | All three are `None` for a clean exit. |
| `return True` in `__exit__` | "I handled it." The error stops here. |
| `@contextlib.contextmanager` | Turns a one-`yield` generator into a manager. |
| `yield value` | The block runs here. `value` goes to `as`. |
| `try` / `finally` around `yield` | Needed so that cleanup also runs when the block fails. |
| `contextlib.suppress(E)` | Ignore error `E` in the block. The standard version of `ignoring`. |
| `contextlib.redirect_stdout(f)` | Send `print` output to `f` for the block. |
| `contextlib.ExitStack()` | Hold a changing number of managers and close them all, last in first out. |
| `os.replace(a, b)` | Rename `a` to `b`, replacing it in one step. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `try` / `finally` around the `yield` in `opened` | On success all is well, but after an error the close line is never recorded. The failure test fails. |
| `return False` to `return True` in `Transaction.__exit__` | The rollback still happens, but the caller never learns the block failed. |
| Write directly to the target in `safe_write` | A crash halfway leaves a half-written file behind. |
| Forget `self.in_use.remove(...)` | The pool slowly runs out of connections. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `open()` without `with` | The file stays open, and buffered text may not be written yet |
| `return True` in `__exit__` | Errors disappear silently |
| `yield` without `try` / `finally` in a generator manager | Cleanup skipped after an error |
| `__enter__` without `__exit__` | `TypeError: 'Resource' object does not support the context manager protocol (missed __exit__ method)` |
| Using a resource after its `with` block | A closed file or connection raises an error |

## Tests

22 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ClassManagerTest` | A normal block, cleanup after an error, swallowing an error and cleanup after an early `return`. |
| `GeneratorManagerTest` | The `@contextmanager` version, a timer that records on failure, `ignoring`, captured output and `ExitStack` order. |
| `TransactionTest` | Commit on success, rollback on failure, the error still raised, and the same dict object. |
| `PoolTest` | Acquire and release, exhaustion, release after an error and a failed acquire changing nothing. |
| `SafeWriteTest` | A good write, a failed write keeping the old file, a failed first write and replacing old content. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (22 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 32, the Typed Product Catalogue, describes data with `dataclasses`, type hints and `Enum` instead of loose dictionaries.

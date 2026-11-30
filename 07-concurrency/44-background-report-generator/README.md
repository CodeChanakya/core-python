# 44 · Background Report Generator

**Phase 07 · Concurrency** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: threads, `ThreadPoolExecutor`, futures and `as_completed`, why order of results is not order of finishing, race conditions and lost updates, `threading.Lock`, `queue.Queue` with a stop signal, `threading.Event` for stopping a loop, `Barrier` to make a test deterministic, and exceptions inside threads.

---

## The problem

A report takes time to build, and a company needs six of them: one per region. Building them one after the other makes the last one wait for the first five. If the slow part is waiting (a database, a web service, a disk), you can let several reports wait at the same time by running them on **threads**. A **thread pool** is the sensible way: you hand it the jobs, and it runs a fixed number at once.

But threads share memory, and that is where the danger lies. Two threads that update the same number can silently lose one of the updates. Results come back in whatever order the jobs finish, not the order you asked for. An error inside a thread vanishes unless you go looking for it. This program builds the reports on a pool, then shows each of those traps with an example that goes wrong **the same way every run** (using a `Barrier` instead of luck), and the tool that fixes it: a `Lock`, a `Queue`, an `Event`, and `future.result()`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-44.svg"><img alt="Flow of Program 44, Background Report Generator, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-44.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A kitchen with three cooks and six orders. The head chef hands out tickets, the cooks work at the same time, plates come out in whatever order they are ready, and a waiter lines them up in the order the tickets were written. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Threads share memory, so any read-modify-write on shared data must be made atomic with a lock or avoided by passing messages through a Queue. A ThreadPoolExecutor returns Futures, as_completed yields them in finishing order, and a Future stores any exception until result() or exception() is called. Threads help when work waits on I/O; for CPU-bound Python code the interpreter lock keeps them from running in parallel, which is why Program 46 uses processes. Tests should force interleavings with Event and Barrier, never with sleep. |

<details>
<summary>Text version of the flow</summary>

1. **Six region names** (input): The reports to build, and how many workers to use. (`src/reports/generator.py`)
2. **Submit to the pool** (work): Each region becomes a job. The pool runs up to N at the same time. (`src/reports/generator.py`)
3. **Collect as they finish** (check): as_completed hands back each result when it is ready. An error becomes data. (`src/reports/generator.py`)
4. **Protect shared data** (store): A Lock, a Queue or an Event stops two threads from damaging one value. (`src/reports/counters.py`)
5. **Results in the order asked for** (result): One result per region, in the original order, whatever the finishing order was. (`src/main.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Seven short demos. Notice that no output depends on how fast anything ran. |
| 2 | [`src/reports/report.py`](src/reports/report.py) | The slow part, written as a plain function with no threads in it. |
| 3 | [`src/reports/generator.py`](src/reports/generator.py) | The thread pool: submit, collect with `as_completed`, put results back in order. |
| 4 | [`src/reports/counters.py`](src/reports/counters.py) | A counter that loses updates, and a counter with a lock. |
| 5 | [`src/reports/pipeline.py`](src/reports/pipeline.py) | Workers taking jobs from a `Queue`, and a stop signal for each. |
| 6 | [`src/reports/ticker.py`](src/reports/ticker.py) | A background loop that can be stopped at once with an `Event`. |
| 7 | [`tests/test_generator.py`](tests/test_generator.py) | How to test threaded code without `sleep`: events and barriers. |
| 8 | [`tests/test_counters.py`](tests/test_counters.py) | The lost update, proven every time. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

From Phase 6 on, the tests use pytest. Install the tools once from the repo root with `python3 -m pip install -r requirements-dev.txt`.

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the pytest tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Six reports on a pool of 3 threads, same answers as one after the other
   region    orders  units      revenue  top product
   Central       41    283   $11,979.65  desk
   East          32    226    $9,583.78  desk
   Islands       41    283   $11,979.65  desk
   North         35    241   $10,687.10  desk
   South         35    241   $10,687.10  desk
   West          32    226    $9,583.78  desk
   identical to building them one by one: True

2. They finish in one order and come back in another
   finished  : ['West', 'South', 'North', 'Islands', 'East', 'Central']
   returned  : ['Central', 'East', 'Islands', 'North', 'South', 'West']

3. One failing report does not lose the others
   North     ok
   Atlantis  ValueError: unknown region 'Atlantis'
   South     ok

4. A lost update, made to happen every time
   two increments, UnsafeCounter value: 1
   8 threads x 1000 increments, SafeCounter value: 8000

5. A queue of jobs and three workers
   60 // 1 -> 60
   60 // 2 -> 30
   60 // 3 -> 20
   60 // 4 -> 15
   60 // 5 -> 12
   60 // 6 -> 10
   60 // 0 -> ZeroDivisionError: integer division or modulo by zero

6. A background loop that can be stopped at once
   at least 3 ticks happened: False
   no more ticks after stop : True

7. The pool's threads are named, and gone when the work is done
   all names start with 'report': True
   threads still running: []
```

## What happens when you run it

1. `generate_all` creates a `ThreadPoolExecutor` with 3 workers and `submit`s six jobs. Each job calls `build_report` for one region. The pool starts three, and starts the next as each finishes.
2. `as_completed(futures)` gives each `Future` the moment it is done, **in the order they finish**, which can differ from run to run. The results are put in a dictionary and finally returned **in the order of the regions you asked for**. Section 2 of the output proves it: the jobs are forced to finish in reverse, and the returned list is still in the original order.
3. A job that raises does not stop the others. `_attempt` turns the error into a `Result` with an `error` text. Without that, the error would sit unseen inside its `Future`.
4. The lost-update demo uses a `Barrier(2)`. Both threads **read** the counter (0), wait for each other at the barrier, and then both **write** 1. Two increments, one result. This is called a **race condition**. In real code the overlap is rare, which is why such bugs appear only in production. The barrier makes it certain, and so testable.
5. `SafeCounter` does the same work inside `with self._lock:`. Only one thread at a time may be inside, so 8 threads x 1000 increments always give 8000.
6. `run_pipeline` is the other classic shape: the main thread puts jobs on a `Queue`, workers take them out, and one **stop signal per worker** tells each to finish. `maxsize` makes `put` wait when the queue is full, so a fast producer cannot flood memory.
7. `Ticker` repeats a function in the background. It waits with `Event.wait(interval)` and not `time.sleep`, so `stop()` wakes it **immediately**, even in the middle of an hour-long wait.

## Which tool for which job

| You want | Use | Why |
|---|---|---|
| Run many independent jobs and collect the answers | `ThreadPoolExecutor` | You get a `Future` per job, and the pool manages the threads. |
| Protect a value that threads update | `threading.Lock` (`with lock:`) | One thread at a time inside the block. |
| Hand work from one thread to others | `queue.Queue` | It is already thread-safe, and `maxsize` gives backpressure. |
| Tell a loop to stop | `threading.Event` | `set()` from anywhere, `wait(timeout)` or `is_set()` in the loop. |
| Limit how many run at once | `threading.Semaphore(n)` | At most `n` threads inside. |
| Make threads meet at one point (mostly in tests) | `threading.Barrier(n)` | All wait until `n` have arrived. |
| CPU-heavy Python code | processes (Program 46) | Threads do not run Python code in parallel. |
| Waiting on many network calls | `asyncio` (Program 45) | Thousands of waits, one thread. |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `threading.Thread(target=f, args=...)` | A thread that will run `f`. `start()` begins it, `join()` waits for it. |
| `daemon=True` | The thread will not keep the program alive at exit. |
| `ThreadPoolExecutor(max_workers=N)` | A pool with at most N threads. Use it in a `with` block, which waits for the jobs and shuts the pool down. |
| `pool.submit(f, x)` | Schedule `f(x)`. Returns a `Future`. |
| `future.result()` | Wait for the answer, or raise the error the job raised. |
| `future.exception()` | The error, or `None`. |
| `as_completed(futures)` | Futures in the order they finish. |
| `pool.map(f, items)` | Like `map`, but on the pool. Results in **input** order. |
| `with lock:` | Take the lock, run the block, release it even if there is an error. |
| `Queue.put` / `Queue.get` | Add or take a job. `get` waits when empty. |
| `task_done()` | Tell the queue a job taken with `get` is finished. |
| `Event.set()` / `Event.wait(t)` | A flag threads can wait on. `wait` returns `True` if it was set. |
| `Barrier(n, timeout=...)` | `wait()` blocks until `n` threads have called it. A timeout raises `BrokenBarrierError` instead of hanging. |
| `thread_name_prefix="report"` | Names threads `report_0`, `report_1` ... so logs make sense. |

## How to test threaded code

- **Never use `time.sleep` to "give the other thread time".** The test passes on your laptop and fails on a busy CI machine.
- Use an `Event` to say "this has happened", and a `Barrier` to say "both are here". Always give them a **timeout**, so a bug fails the test instead of hanging it.
- Make the code take its collaborators as arguments (as `generate_all` takes `build`), so a test can hand in a function that waits for a signal.
- Assert on results and on *order of events you forced*, not on how long anything took.

## What changes if you change the code

| Change | What the tests say |
|---|---|
| Return `finished` values in finishing order, not request order | `test_results_keep_the_order_asked_for...` fails |
| Remove the `try/except` in `_attempt` | The error-capture test fails, and the other reports are lost |
| Remove the lock in `SafeCounter.increment` | `test_the_lock_keeps_every_update` can fail (a real race, so not every run) |
| Run on 1 worker with the barrier test | `BrokenBarrierError`: the jobs could never meet |
| Use `time.sleep(interval)` in `Ticker` | `test_stop_wakes_a_long_sleep_at_once` takes an hour |
| Forget the stop signals in `run_pipeline` | The workers wait forever and the test hangs (the timeout in `join` is the safety net you should add) |

## Common mistakes

| Mistake | What you see |
|---|---|
| `counter += 1` from several threads | Totals a little too low, now and then |
| Never calling `result()` | An error that vanishes |
| Two locks taken in different orders | The program freezes |
| Sleeping to "wait for the thread" | Tests that fail only on slow machines |
| `Queue.get()` with no stop signal | Workers that never finish, and a program that never exits |
| Thinking more threads means faster | For CPU-bound work they are slower, because only one runs Python at a time |
| Sharing a list or dict and iterating while another thread changes it | `RuntimeError: dictionary changed size during iteration` |

## Tests

46 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_report.py` | The report numbers checked by hand, ties, empty input and unknown regions. |
| `test_generator.py` | Same answers as a loop, order kept when finishing in reverse, real concurrency proven with a barrier, errors as results and progress on the calling thread. |
| `test_counters.py` | A lost update forced every time with a barrier, the lock fixing it, and why a barrier cannot be reached inside a lock. |
| `test_pipeline.py` | Order, captured errors, backpressure, every item handled exactly once and workers joined. |
| `test_ticker.py` | Ticking, stopping at once, stopping twice, the context manager and an error kept from the thread. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 9 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (46 tests) and `./run.sh --solutions` passes (9 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 45, Async Web Fetcher, handles many waiting tasks on one thread with `asyncio`, using `async` and `await`.

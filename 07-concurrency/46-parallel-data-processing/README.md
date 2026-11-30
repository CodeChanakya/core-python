# 46 · Parallel Data Processing

**Phase 07 · Concurrency** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `multiprocessing` and `ProcessPoolExecutor`, why CPU-bound Python needs processes and not threads, the `spawn` start method and the `if __name__ == "__main__"` guard, pickling (what can cross the process boundary), map and reduce, chunking, shared state with `multiprocessing.Value`, errors from child processes, and a command-line tool that counts words across many files.

---

## The problem

Threads (Program 44) share one Python interpreter, and that interpreter lets only one thread run Python code at a time. So for **CPU-bound** work (counting, parsing, number crunching) threads do not use more than one core. **Processes** do: each process is a separate Python with its own memory, and the operating system runs them on different cores at the same time.

The price is that processes **share nothing**. Everything you send them (their arguments) and everything they send back (their results) is copied through a pipe, which requires it to be **picklable**. This program counts words across a corpus and primes below a limit by cutting the work into chunks, **mapping** a function over the chunks in a pool of processes, and **reducing** the partial answers into one. A command-line tool applies the same idea to a folder of text files. Every run gives the same output, and the tests prove that the parallel answer equals the serial one.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-46.svg"><img alt="Flow of Program 46, Parallel Data Processing, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-46.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A post office sorting a mountain of letters. The manager splits the mountain into trays, gives each tray to a clerk in a separate room, and at the end adds up the clerks' tallies. The clerks cannot see each other's trays. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | CPython threads share one global interpreter lock, so CPU-bound Python code runs on one core at a time. multiprocessing starts separate interpreters: with spawn, each child imports the main module again, so startup code needs the __main__ guard, and arguments and results travel by pickle, which sends functions by name and refuses lambdas, open files and locks. Parallel speed-up is limited by start-up cost, copying cost and the cores available, so chunks must be large enough to repay the overhead. |

<details>
<summary>Text version of the flow</summary>

1. **Documents or a range** (input): A corpus, a limit, or a folder of text files. (`src/pardata/corpus.py`)
2. **Cut into chunks** (work): chunked and split_range give each process a piece of about the same size. (`src/pardata/mapreduce.py`)
3. **Map in processes** (check): pool.map pickles each chunk, runs the task in a child, and pickles the answer back. (`src/pardata/tasks.py`)
4. **Reduce the answers** (store): merge_counters and sum combine the partial results into one. (`src/pardata/mapreduce.py`)
5. **The same as serial** (result): A table of results that must equal the one-process answer exactly. (`tests/test_parallel.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos. Run it, then read how each answer is produced. |
| 2 | [`src/pardata/tasks.py`](src/pardata/tasks.py) | The functions that run in the child processes. They are plain, top-level functions: that is required. |
| 3 | [`src/pardata/mapreduce.py`](src/pardata/mapreduce.py) | Chunking, the pool, map, and merging the partial results. |
| 4 | [`src/pardata/corpus.py`](src/pardata/corpus.py) | A made-up corpus that is the same on every machine. |
| 5 | [`src/pardata/cli.py`](src/pardata/cli.py) | A command that counts words across the `.txt` files of a folder. |
| 6 | [`tests/test_parallel.py`](tests/test_parallel.py) | Parallel equals serial, errors crossing the boundary, a barrier across processes. |
| 7 | [`broken/`](broken/) | A lambda that cannot be pickled, memory that is not shared, and a missing main guard. |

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
1. Count the words of 40 documents, on 2 processes
   words in total : 20000 | different words: 37
   the       3273
   and       1179
   to         826
   data       794
   of         794
   same answer as one process, counted serially: True

2. How the work is cut up
   chunked(range(10), 4) : [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9]]
   split_range(10, 3)    : [(0, 4), (4, 7), (7, 10)]
   split_range(100000, 4): [(0, 25000), (25000, 50000), (50000, 75000), (75000, 100000)]

3. Primes below 200,000, in 8 ranges on 2 processes
   parallel: 17984 | serial: 17984

4. The work really ran in other processes
   the parent is not one of them: True
   no more than 2 different workers: True

5. An error in a child comes back to the parent
   ValueError: three is not allowed
   and the pool is still usable: [1, 4]

6. Memory is NOT shared
   the child's list grows       : [1, 2, 3]
   the parent's list afterwards : []

7. A counter that IS shared, with a lock: 4 processes x 250 increments
   total: 1000

8. Two processes meet at a barrier shared between them
   both got past it, on different processes: True
```

## What happens when you run it

1. `make_corpus` builds 40 documents of 500 words each with a tiny hand-written number generator, so the corpus is identical on every machine. Low-numbered words are much more common, as in real text.
2. `make_pool(2)` starts a `ProcessPoolExecutor` with the **spawn** method: each child is a brand-new Python that imports the project's modules. `parallel_word_count` then does the classic **map and reduce**:
   - **chunk:** `chunked` cuts the 40 documents into lists of 5;
   - **map:** `pool.map(count_words_in_chunk, chunks)` sends each chunk to a child (pickled), the child counts it, and the `Counter` comes back (pickled again);
   - **reduce:** `merge_counters` adds all the partial counters into one.
3. The answer is compared with `serial_word_count`, which does the same work in one process. They must be **equal**. If parallel code gives a different answer from serial code, it is wrong, however fast it is.
4. `split_range(limit, parts)` cuts `0..limit` into ranges that cover it exactly once, so each process counts the primes in its own range, and the counts are added.
5. Sections 4 and 5 show what crosses the boundary. The child has its own **process id**. An **error** raised in the child is pickled, sent back and raised in the parent by `pool.map`, and the pool carries on.
6. Section 6 is the surprise for most people: the child's global list grows, and the parent's stays empty. **Processes do not share memory.**
7. Section 7 shows the opposite on purpose: a `multiprocessing.Value` is memory that *is* shared, and the lock makes `value += 1` safe, so 4 x 250 gives exactly 1000.
8. Section 8 proves that the children truly run at the same time: a `Barrier` that both children must reach before either may continue. One at a time could never pass it.

## Threads, async or processes?

| Your work is mostly | Use | Why |
|---|---|---|
| Waiting for network or disk, a few dozen jobs | threads (Program 44) | The interpreter lock is released while waiting. |
| Waiting for thousands of connections | `asyncio` (Program 45) | One thread, very cheap tasks. |
| Computing (counting, parsing, maths) | processes (this program) | Each process has its own interpreter, so they run on different cores. |
| Tiny pieces of work | none of them | Starting and copying cost more than the work. Do it in one process. |

## What can cross the boundary

| Can be sent (pickled) | Cannot be sent |
|---|---|
| numbers, strings, bytes, `None` | a `lambda` or a function defined inside another function |
| lists, tuples, dicts, sets of those | an open file, a socket, a database connection |
| `Counter`, `datetime`, `Decimal`, dataclasses | a `Lock` (send it through `initializer` or `Process(args=...)`, not as a task argument) |
| top-level functions (sent as their **name**) | a generator |
| exceptions (they come back and are re-raised) | anything that holds one of the items in the right column |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `multiprocessing.get_context("spawn")` | Choose how children start. `spawn` = a fresh Python, the same on every operating system. |
| `ProcessPoolExecutor(max_workers=N, mp_context=...)` | A pool of N child processes, with the same `submit` / `map` / `Future` interface as the thread pool. |
| `pool.map(f, chunks)` | Run `f` on every chunk in the children. Results come back **in input order**. |
| `if __name__ == "__main__":` | Code under it runs only when the file is started directly, not when a child imports it. **Required** with spawn. |
| `initializer=f, initargs=(x,)` | `f(x)` runs once in each child as it starts. |
| `multiprocessing.Value("i", 0)` | An integer in shared memory. `get_lock()` gives its lock. |
| `Process(target=f, args=(...))` | Start one process by hand. `start()` begins it, `join()` waits, `exitcode` is 0 on success. |
| `Barrier(n)` | `wait()` blocks until `n` processes have called it. |
| `chunksize` | An option of `pool.map` that sends several items per message, to cut the copying cost. |
| `os.cpu_count()` | How many cores the operating system reports. |

## Measuring: is it really faster?

`python3 src/benchmark.py` times the serial and the parallel versions on a larger job and prints the result. **The numbers depend on your machine**, so nothing in this program's tests or expected output depends on them. What you will usually see:

- With enough work per task, 2 processes take a bit more than half the time of 1, and so on up to the number of cores you have.
- With little work per task, parallel is **slower**: starting the processes and copying the data costs more than it saves.
- More processes than cores do not help.

## What changes if you change the code

| Change | What happens |
|---|---|
| Replace `count_words_in_chunk` with a lambda | The pool cannot pickle it, and `pool.map` fails |
| Remove the `if __name__ == "__main__":` guard from `main.py` | Every child re-runs the demo: `RuntimeError` about the bootstrapping phase |
| Use chunks of 1 document | Same answer, but much more copying, so slower |
| Merge counters with `=` instead of `update` | The parent's total is wrong: only the last chunk survives |
| Increment the shared value without the lock | Totals that are sometimes too low: a lost update, between processes this time |
| Start the pool with 8 processes on a 2-core machine | Same answer, no faster |

## Common mistakes

| Mistake | What you see |
|---|---|
| No `__main__` guard | `RuntimeError: An attempt has been made to start a new process before the current process has finished its bootstrapping phase` |
| A lambda or nested function as the task | `Can't pickle ...` |
| Expecting a child to change the parent's list | The list is unchanged |
| Sending a huge object to every task | The copying takes longer than the work |
| Judging speed on tiny inputs | Parallel looks slower, and it is, for that size |
| Calling `pool.map` on a function that prints | Output from the children arrives in any order |
| Forgetting that a child has no state from the parent | `NameError` or an empty global in the child |

## Tests

76 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_mapreduce.py` | Chunking, ranges that cover everything exactly once, merging in any order, ties, and a corpus that is always the same. |
| `test_tasks.py` | Primes against known counts, word counting and the failing function, all in one process. |
| `test_parallel.py` | Real processes: parallel equals serial for any chunking, order kept, other pids, errors crossing the boundary, no shared memory, pickling limits, a locked shared counter and a barrier between processes. |
| `test_cli.py` | The word-count command on a temporary folder, one process against two, and every error. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 9 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (76 tests) and `./run.sh --solutions` passes (9 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Phase 8, the capstones, starts with Program 47, Enterprise Banking System: SQLite, transactions and tests, using everything from Phases 1 to 7.

# 50 · Concurrent Order Processing System

**Phase 08 · Capstones** &nbsp;|&nbsp; **Level:** Advanced &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: an `asyncio.Queue` pipeline with a bounded size (back-pressure) and several worker tasks, `asyncio.TaskGroup`, `asyncio.Lock` and why `await` in the middle of a check-then-update is a race, retries with exponential delay and an injectable `sleep`, `asyncio.to_thread` for blocking work, `threading.Lock` for state shared by threads, idempotency, cancellation without leaking stock, and invariants (one result per order, stock never lost) that hold however the tasks interleave.

---

## The problem

A shop receives hundreds of orders at once. For each one it must reserve the stock, charge a card (which takes time and sometimes fails for a moment), write an invoice (blocking work) and ship. Doing them one after another is slow, and doing them all at the same time is dangerous: two orders can grab the last item, a retry can charge twice, and a shutdown can leave stock reserved for ever.

This capstone builds the pipeline that does it safely, from the three ideas of Phase 7: **`asyncio`** for the waiting, **threads** for blocking calls, and **locks** for shared data. A producer puts orders in a **bounded queue**, a few **workers** take them, and a **report** says what happened to every single order. Failures are results, not crashes. Every demo and test checks **invariants** that must hold however the tasks happen to interleave: each order gets exactly one result, and no stock is ever lost or invented. Nothing prints a time, and retries use a fake `sleep`, so every run is the same.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-50.svg"><img alt="Flow of Program 50, Concurrent Order Processing System, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-50.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A warehouse with one conveyor belt that holds only a few parcels. A loader puts parcels on the belt and must wait when it is full. Three packers take parcels off; each one reserves the item, takes payment and prints the label. At the end there is one slip for every parcel. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The pipeline is a bounded asyncio.Queue feeding N worker tasks inside a TaskGroup, so structured concurrency guarantees none outlive the call and cancellation propagates. Correctness is stated as invariants (one Result per input in input order, stock conserved) rather than as exact schedules. An asyncio.Lock protects the read-await-write sequence; blocking work uses asyncio.to_thread with a threading.Lock around shared counters; reservations are released in a finally clause so declines, errors and cancellation all restore stock. Retries use an injectable sleep so time is never part of a test. |

<details>
<summary>Text version of the flow</summary>

1. **Orders on a queue** (input): A producer puts them on a bounded queue and waits when it is full. (`src/procsys/pipeline.py`)
2. **Reserve under a lock** (check): One task at a time between reading and writing the stock. (`src/procsys/inventory.py`)
3. **Charge with retries** (work): Temporary errors wait 0.1 s, 0.2 s, 0.4 s. A declined card does not retry. (`src/procsys/retry.py`)
4. **Invoice in a thread** (store): Blocking work runs off the event loop, and a lock guards the shared counters. (`src/procsys/invoices.py`)
5. **One result per order** (result): Shipped, out of stock, declined, failed, duplicate, invalid or error. (`src/procsys/models.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos: a normal run, a stock shortage, retries, a declined card, a duplicate, limits, a race and a cancelled run. |
| 2 | [`src/procsys/pipeline.py`](src/procsys/pipeline.py) | The producer, the workers and what happens to each order. The heart of the program. |
| 3 | [`src/procsys/inventory.py`](src/procsys/inventory.py) | Stock with a lock, and an `await` in the middle on purpose. |
| 4 | [`src/procsys/retry.py`](src/procsys/retry.py) | Exponential delays, with a `sleep` you can replace. |
| 5 | [`src/procsys/gateway.py`](src/procsys/gateway.py) | A fake payment service that fails exactly when you tell it to. |
| 6 | [`src/procsys/invoices.py`](src/procsys/invoices.py) | Blocking work run in a thread, and a counter that threads share safely. |
| 7 | [`tests/test_pipeline.py`](tests/test_pipeline.py) | Invariants, limits, cancellation and bugs injected on purpose. |
| 8 | [`broken/`](broken/) | An unlocked check-then-update, a queue that never finishes, and a lost update between threads. |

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
1. Eight orders, three workers, enough stock
   outcome: {'shipped': 8} | stock left: 12
   invoices written by threads: 8 | first invoice: INV-A01 cust1 MS-2 x1

2. Ten orders for six items
   outcome: {'out_of_stock': 4, 'shipped': 6} | stock left: 0
   one result for every order: True

3. A busy payment gateway: retries wait 0.1 s, then 0.2 s (here, without really waiting)
   A01: shipped  after 3 attempt(s)
   A02: failed   after 3 attempt(s)
   A03: shipped  after 1 attempt(s)
   delays that would have been waited: [0.1, 0.2, 0.1, 0.2] | plan for 4 attempts: [0.1, 0.2, 0.4]
   stock left (the failed order gave its item back): 3

4. A declined card is not retried, and gives the stock back
   outcome: {'declined': 1, 'shipped': 2} | A02 was charged 1 time | stock left: 3

5. The same order sent twice is processed once
   outcome: {'duplicate': 2, 'shipped': 2} | stock left: 3

6. How much runs at once
   shipped: 30 | never more than 5 charges at once: True | more than one at a time: True

7. Why a lock: two orders race for the last item
   lock off: shipped 2, stock left -1
   lock on : shipped 1, stock left 0

8. Cancelling a run gives every reservation back
   the run was stopped by a timeout
   stock after the cancel: 10 (10 at the start)
   no task left running: True
```

## What happens when you run it

1. `process_orders` creates a **bounded** `asyncio.Queue`, one **producer** task and N **worker** tasks, all inside one `asyncio.TaskGroup`. The producer puts `(index, order)` on the queue and waits whenever it is full. That waiting is **back-pressure**: a fast producer cannot bury a slow consumer. When the orders run out, it puts one `None` for each worker, and each worker stops when it sees one.
2. A worker takes an order and calls `handle`. `handle` is where the rules live:
   - an order id already seen is a **duplicate**: nothing is reserved and nothing is charged;
   - a bad quantity is **invalid**;
   - stock is reserved under the **lock**, otherwise the order is **out of stock**;
   - the card is charged through `retry`, which waits 0.1 s, 0.2 s, 0.4 s between attempts (here a fake `sleep` records the delays and returns at once);
   - a **declined** card is not retried, and a gateway that never recovers is **failed** after the last attempt. In both cases the stock goes back;
   - on success the invoice is made with `asyncio.to_thread`, because blocking work on the event loop would freeze every other task.
3. A worker writes its `Result` into `results[index]`, so the report is in the order the orders came in, however the workers interleave.
4. `finally: queue.task_done()` marks each item finished, even when handling it fails.
5. Section 7 shows the race: with the lock **off**, two orders for the last item both ship. With it **on**, one does.
6. Section 8 cancels the whole run while every charge is waiting. `asyncio.timeout` cancels the tasks, the `finally` block in `handle` gives every reservation back, and the stock is 10 again.

## Invariants, not schedules

You cannot say which of two workers will run first, and a good test does not try. It states what must be true **whatever** the order:

| Invariant | Test |
|---|---|
| Exactly one `Result` per order, in input order | `check_invariants` after every run |
| Stock left = stock at the start minus what shipped | `check_invariants` |
| Never more charges in flight than workers | `test_never_more_charges_at_once_than_workers` |
| Any worker and queue size gives the same totals | `test_any_shape_gives_the_same_totals`, six shapes |
| A cancelled run leaks nothing | `test_cancelling_a_run_gives_every_reservation_back` |

## Which tool for which job

| The problem | The tool | Where |
|---|---|---|
| Many things waiting on a network | `asyncio` tasks | the workers |
| A producer faster than the consumers | a bounded `Queue` | `queue_size` |
| Only one task may be inside a section | `asyncio.Lock` | `Inventory.reserve` |
| Blocking code inside async code | `asyncio.to_thread` | `make_invoice` |
| Several threads change one value | `threading.Lock` | `Stats.add` |
| A temporary failure | retry with doubling waits | `retry` |
| Any task may be cancelled | `try` / `finally` | `handle` |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `asyncio.Queue(maxsize=n)` | A queue that makes `put` wait when it holds `n` items. |
| `queue.task_done()` | Say that one item taken with `get()` is finished. `join()` waits for all of them. |
| `asyncio.TaskGroup()` | A block that waits for every task made inside it, and cancels the rest if one fails. |
| `asyncio.Lock()` | `async with lock:` lets one task in at a time. A task that waits lets others run. |
| `asyncio.to_thread(f, *args)` | Run a normal function in a thread and await its result. |
| `asyncio.timeout(seconds)` | A block that cancels what is inside it when the time runs out, and raises `TimeoutError`. |
| `asyncio.all_tasks()` | Every task still running on this loop. The demos use it to prove nothing is left behind. |
| `threading.Lock()` | The same idea for threads. |
| `threading.Barrier(n)` | Makes `n` threads wait for each other, so a race happens every time in a demo. |
| `finally:` | Runs when the block ends by success, error **or cancellation**. |
| `# noqa: BLE001` | A linter note: catching `Exception` here is on purpose. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Use `Inventory(..., safe=False)` | Two tasks sell the last item (the stock goes to -1). A test and a demo show it |
| Write `have - qty` instead of the change | A release that lands between the read and the write is overwritten: stock is lost. The declined-card test caught this while the program was being written |
| Remove `inventory.release` from the `finally` | Declined, failed and cancelled orders lose stock |
| Remove `task_done()` | `queue.join()` hangs. Here nothing joins, so the broken demo shows it separately |
| Call `make_invoice` directly instead of `to_thread` | Everything still works, but the event loop is blocked for the length of each invoice |
| Make `queue_size` huge | No back-pressure: the whole batch is queued at once |
| Retry on `PaymentDeclined` | A refused card is charged again and again |
| Put `await asyncio.sleep(2)` in the retry instead of the fake | Every run is two seconds slower and the delays can no longer be asserted |

## Common mistakes

| Mistake | What you see |
|---|---|
| Believing "no threads, so no races" | Check-then-update with an `await` between loses updates |
| A lock held while waiting for the network | Everything queues behind one slow call |
| `time.sleep` inside a coroutine | The whole loop freezes |
| Swallowing `CancelledError` | A timeout that does not stop anything |
| Retrying without a limit or a delay | A busy server is hammered harder |
| Retrying something that is not safe to repeat | A customer is charged twice. Retries need idempotency |
| Asserting the order in which workers finished | A test that fails one run in twenty |

## Tests

52 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_inventory.py` | The lock keeps the last item from being sold twice, and a test shows the oversell when the lock is off. |
| `test_retry.py` | The delays, giving up with no last wait, and errors that must not be retried. |
| `test_pipeline.py` | Invariants over six worker and queue shapes, concurrency limits, retries, declines, duplicates, bad input, a bug in one order and a cancelled run. |
| `test_stats.py` | Eight threads add 48,000 times and nothing is lost. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 7 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (52 tests) and `./run.sh --solutions` passes (7 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 51, the Library Management System, is yours to build alone: a specification, a starter kit, tests that tell you how far you have got, and a grading rubric.

# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 race_unlocked_stock.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A check and an update with an `await` between them

`race_unlocked_stock.py`

```text
['Asha got it', 'Ravi got it']
stock left: 0 <- the last mouse was sold twice
asyncio has no threads here, but an await is a place where other tasks run. Guard check-then-update with an asyncio.Lock.
```

Both tasks read a stock of 1 before either wrote it, so both sold the last item. `asyncio` has no threads here, yet the `await` is a place where other tasks run. `Inventory` holds an `asyncio.Lock` across the read and the write.

## A worker that forgets `task_done()`

`queue_never_finishes.py`

```text
queue.join() never returned: the queue is empty but task_done() was never called
Every get() needs exactly one task_done(), even when the work fails. Put it in a finally block.
```

`queue.join()` waits until every item taken from the queue has been marked done. The worker took all three and never said so. The pipeline calls `task_done()` in a `finally` block, so even a failing order is counted.

## A lost update between threads

`lost_update_threads.py`

```text
two threads each added 10 to 0, and the total is 10 <- one update was lost
Read-add-write is three steps. Put it inside `with lock:` (see Stats in invoices.py).
```

Both threads read 0, both wrote 10, and one addition vanished. A `threading.Lock` around read, add and write makes it one indivisible step, as in `Stats.add`.

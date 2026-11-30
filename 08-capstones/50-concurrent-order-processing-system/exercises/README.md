# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. In section 7 the lock is off and the last item is sold twice. Say exactly where the other task gets in, and why there are no threads.

<details>
<summary>Hint 1</summary>

Find the `await asyncio.sleep(0)` in `Inventory._reserve`.

</details>

## 2. Beginner

Write `retry_delays(base, attempts)`: the waits between attempts, doubling each time. Four attempts have three waits.

<details>
<summary>Hint 1</summary>

`base * 2**step` for `step` in `range(attempts - 1)`.

</details>

## 3. Intermediate

Write `gather_limited(factories, limit)`: run the coroutines at most `limit` at a time, and return the results in the order of the factories.

<details>
<summary>Hint 1</summary>

An `asyncio.Semaphore`, and a `TaskGroup`.

</details>

## 4. Intermediate

Give `Order` a `priority` and make workers take the lowest number first, using `asyncio.PriorityQueue`. Prove it with a test that uses one worker.

<details>
<summary>Hint 1</summary>

Queue items must be comparable: `(priority, index, order)`.

</details>

## 5. Intermediate

Write a `SafeCounter` class that many threads can add to without losing updates, and test it with a `threading.Barrier`.

<details>
<summary>Hint 1</summary>

`with self._lock:` around the whole `+=`.

</details>

## 6. Challenge

Add a dead-letter list to the report: orders that ended `failed` or `error`, with a `replay` function that processes them again. Make sure a replay cannot ship an order twice.

<details>
<summary>Hint 1</summary>

The `seen` set is the idempotency guard. What must replay do with it?

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

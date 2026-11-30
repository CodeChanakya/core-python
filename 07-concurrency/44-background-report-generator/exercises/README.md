# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py` twice. Which lines never change? Which lines of section 2 explain why the pool returns results in the order you asked for?

<details>
<summary>Hint 1</summary>

Look at `finished` and `returned`, and at the last line of `generate_all`.

</details>

## 2. Beginner

Write `parallel_map(func, items, workers)`: like `map()`, on threads, results in input order, errors raised on the calling thread.

<details>
<summary>Hint 1</summary>

`ThreadPoolExecutor.map` already keeps the order.

</details>

## 3. Intermediate

Write a `Tally` class that counts keys from many threads without losing a count. Prove it with 8 threads.

<details>
<summary>Hint 1</summary>

One lock, held inside `add` and `snapshot`.

</details>

## 4. Intermediate

Add an `on_error` option to `generate_all` that is called for each failed report. Where does it run, and does it need a lock?

<details>
<summary>Hint 1</summary>

It runs in the same place as `on_done`.

</details>

## 5. Intermediate

Write `run_limited(tasks, limit)` that never runs more than `limit` callables at once, and returns the most that did. Use `threading.Semaphore`.

<details>
<summary>Hint 1</summary>

A `Barrier` of size `limit` in the test makes the maximum certain.

</details>

## 6. Challenge

Add `stop_on_error=True` to `generate_all`: after the first failure, cancel every report that has not started (`shutdown(cancel_futures=True)`), and mark them `"cancelled"`.

<details>
<summary>Hint 1</summary>

A future that is already running cannot be cancelled.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

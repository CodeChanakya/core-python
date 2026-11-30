# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. In section 3, why does fetching `/pair` alone time out, but two fetches together succeed? What is the server waiting for?

<details>
<summary>Hint 1</summary>

Look at `meets` in `server.py`.

</details>

## 2. Beginner

Write `async def run_all(*coroutines)` that runs them at the same time and returns the results in the order given.

<details>
<summary>Hint 1</summary>

`asyncio.TaskGroup`, then `task.result()` for each task.

</details>

## 3. Intermediate

Write `with_retries(make_attempt, attempts, sleep)` that waits 1, 2, 4 seconds between tries. Hand `sleep` in, so a test does not really wait.

<details>
<summary>Hint 1</summary>

`make_attempt` must create a new coroutine each time: a coroutine can be awaited only once.

</details>

## 4. Intermediate

Make `fetch` follow one redirect (`301` or `302` with a `Location` header). First add a redirecting page to `FakeSite`, and write the test.

<details>
<summary>Hint 1</summary>

The server must send a `Location:` header, and the client must read the headers.

</details>

## 5. Intermediate

Write `map_limited(function, items, limit)`: await `function(item)` for every item, never more than `limit` at once, results in order.

<details>
<summary>Hint 1</summary>

`asyncio.Semaphore`.

</details>

## 6. Challenge

Write `async def fetch_stream(...)`, an async generator that yields each outcome as soon as it is ready (use `asyncio.as_completed`). Show the first result before the slowest page has answered.

<details>
<summary>Hint 1</summary>

`async for outcome in fetch_stream(...)`. An event-controlled page makes the order certain.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Find the port the server uses. Why does the output never print it, and why is that good for the tests?

<details>
<summary>Hint 1</summary>

`server_address[1]` is chosen by the system each time (port 0).

</details>

## 2. Beginner

Write `build_url(base, path, **params)` that encodes the query safely and leaves out `None` values.

<details>
<summary>Hint 1</summary>

`urllib.parse.urlencode` does the encoding.

</details>

## 3. Intermediate

Write `backoff_delays(retries, first, factor, maximum)`. Why cap the delay?

<details>
<summary>Hint 1</summary>

Without a cap, the sixth pause is already many seconds.

</details>

## 4. Intermediate

Add a `/forecast?city=...&days=3` route to the server and a `get_forecast` method to the client. Add tests.

<details>
<summary>Hint 1</summary>

Return a list of days and check `days` is a whole number from 1 to 5.

</details>

## 5. Intermediate

Write `parse_retry_after(value)` for the `Retry-After` header.

<details>
<summary>Hint 1</summary>

Whole seconds, or `None` for anything else.

</details>

## 6. Challenge

Make the client wait as long as the `Retry-After` header says (up to a limit). Which test needs a change?

<details>
<summary>Hint 1</summary>

The `503` reply already sends the header.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

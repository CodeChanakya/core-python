# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. For each of the five orders, say which double did the work: stub, spy, fake or recorder of waits.

<details>
<summary>Hint 1</summary>

`StubGateway`, `SpyMailer`, `FakeRepo` and `SleepRecorder` are in `doubles.py`.

</details>

## 2. Beginner

Write a `RecordingMailer` with `subjects()`, `sent_to(address)` and `last()`. Test each method.

<details>
<summary>Hint 1</summary>

`last()` on an empty list needs a clear error.

</details>

## 3. Intermediate

Write a `retry(operation, attempts, sleep)` helper that waits 1, 2, 4 seconds between tries and never after the last one. Test it with a `Mock(side_effect=[...])`.

<details>
<summary>Hint 1</summary>

Pass `sleep` in, as the service does.

</details>

## 4. Intermediate

Wrap the stub gateway in `Mock(wraps=stub)` and write a test that proves a duplicate order never calls the gateway at all.

<details>
<summary>Hint 1</summary>

Place the order once, reset the mock with `reset_mock()`, then place it again.

</details>

## 5. Intermediate

Write an `ExpiringCache(clock, ttl)` whose entries vanish after `ttl` seconds. Test it with a clock you move by hand.

<details>
<summary>Hint 1</summary>

Store the expiry time next to each value.

</details>

## 6. Challenge

Make the service survive a failing mailer: if `mailer.send` raises after a successful charge, the order must still be saved and the outcome must be `"paid"`. Write the failing test first.

<details>
<summary>Hint 1</summary>

Catch the error around the `send` only, and decide what to do with it.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

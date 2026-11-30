# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Section 4 tries to buy 5 mice and 4 monitors, but only 3 monitors exist. Why are the mice not reserved either? Which method guarantees that?

<details>
<summary>Hint 1</summary>

Read `Catalog.reserve` and find the two loops.

</details>

## 2. Beginner

Write `percent_of(cents, percent)` with whole numbers only, rounding half up. 10% of 10.95 must be 1.10.

<details>
<summary>Hint 1</summary>

Add 50 before dividing by 100.

</details>

## 3. Intermediate

Write `three_for_two(unit_prices)`: in every group of three items, the cheapest is free. Return the cents taken off. Think about which items to group together.

<details>
<summary>Hint 1</summary>

Sort from dearest to cheapest, then take every third one.

</details>

## 4. Intermediate

Add `Status.RETURNED`, reachable from `DELIVERED` only, and `OrderService.return_order` that restocks and refunds. Update the table and the lifecycle tests.

<details>
<summary>Hint 1</summary>

`test_every_pair_of_statuses` will tell you what else needs to change.

</details>

## 5. Intermediate

Write `reachable(table, start)`: every status you can get to from `start` by following the transition table.

<details>
<summary>Hint 1</summary>

Keep a set of states already seen, and a list still to visit.

</details>

## 6. Challenge

Make `place_order` safe to retry: it takes a `request_id`, and a second call with the same id returns the first order instead of creating another and reserving more stock.

<details>
<summary>Hint 1</summary>

A dict from request id to order. What happens if the first attempt failed?

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

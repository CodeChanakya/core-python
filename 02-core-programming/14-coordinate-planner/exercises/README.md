# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add a fifth stop to `STOPS` and predict which stop is now nearest to the origin.

<details>
<summary>Hint 1</summary>

Work out each distance first.

</details>

## 2. Beginner

Write `farthest_pair(points)` returning the two points furthest apart.

<details>
<summary>Hint 1</summary>

Compare every pair once: `j` starts at `i + 1`.

</details>

## 3. Intermediate

Write `centroid(points)`, the average x and the average y as a tuple.

<details>
<summary>Hint 1</summary>

`xs, ys = zip(*points)` splits pairs into two lists.

</details>

## 4. Intermediate

Make `Stop` carry a `kind` ("shop", "park") and print stops grouped by kind.

<details>
<summary>Hint 1</summary>

Add `"kind"` to the namedtuple fields and update every `Stop(...)`.

</details>

## 5. Intermediate

Write a test that proves `move` does not change the original point.

<details>
<summary>Hint 1</summary>

Keep the original in a variable and compare it afterwards.

</details>

## 6. Challenge

Write `sort_by_distance(start, points)` without calling `sqrt`.

<details>
<summary>Hint 1</summary>

Squared distance orders points the same way as distance.

</details>

---

A worked answer to exercises 2, 3, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

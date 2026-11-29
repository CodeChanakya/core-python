# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Write `reverse_triangle(rows)` so the widest row comes first.

<details>
<summary>Hint 1</summary>

`range(rows, 0, -1)` counts down.

</details>

## 2. Beginner

Print the table of 12 up to 20 lines, and check the last line by hand.

<details>
<summary>Hint 1</summary>

The second argument of `multiplication_table` is `up_to`.

</details>

## 3. Intermediate

Write `diamond(size)`: a pyramid followed by the same pyramid upside down.

<details>
<summary>Hint 1</summary>

Build the top half, then add it back in reverse without the last row.

</details>

<details>
<summary>Hint 2</summary>

A slice such as `top[-2::-1]` walks backwards from the second last row.

</details>

## 4. Intermediate

Change `fizzbuzz` so the words come from a dictionary of {3: "Fizz", 5: "Buzz"}.

<details>
<summary>Hint 1</summary>

Join the words whose key divides n; if the result is empty, use the number.

</details>

## 5. Intermediate

Write `count_collatz_steps(start, limit)` that gives up with `ValueError` after `limit` steps.

<details>
<summary>Hint 1</summary>

Count in a variable, test it before each step.

</details>

## 6. Challenge

Rewrite `primes_up_to` so each candidate is only tested against divisors up to its square root.

<details>
<summary>Hint 1</summary>

`for divisor in range(2, int(candidate ** 0.5) + 1)`. Check the tests still pass.

</details>

---

A worked answer to exercises 1, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

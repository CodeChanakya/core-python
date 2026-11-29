# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add two more students to `STUDENTS`, one exactly on a boundary, and read the result before you run it.

<details>
<summary>Hint 1</summary>

A student with exactly 75 marks is a B.

</details>

## 2. Beginner

Write `is_leap_year(year)` using `if` / `elif` / `else`.

<details>
<summary>Hint 1</summary>

Divisible by 400: yes. Else by 100: no. Else by 4: yes. Else no.

</details>

## 3. Beginner

Change `PASS_MARKS` to 45 and predict which tests fail before you run them.

<details>
<summary>Hint 1</summary>

Tests with a mark between 40 and 44.

</details>

## 4. Intermediate

Write `plus_minus_grade(marks)`: B+ for the top three marks of a band, B- for the bottom three.

<details>
<summary>Hint 1</summary>

Work out the low and high mark of each band first.

</details>

## 5. Intermediate

Add a rule: a student who is within two marks of passing, with 90% attendance or more, gets "Grace pass". Write the tests first.

<details>
<summary>Hint 1</summary>

Which function owns a rule about passing?

</details>

<details>
<summary>Hint 2</summary>

Decide what 38 and 37 should do before you write any code.

</details>

## 6. Challenge

Write `fizzbuzz_word(number)` using `match` on a pair of booleans.

<details>
<summary>Hint 1</summary>

`match (a, b):` with `case (True, True):`.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

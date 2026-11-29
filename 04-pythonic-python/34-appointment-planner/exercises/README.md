# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Why is "touching is fine" accepted but "overlap" refused? Write the rule as one comparison.

<details>
<summary>Hint 1</summary>

Look at `overlaps`: `<` and not `<=`.

</details>

## 2. Beginner

Write `age_on(birthday, today)` that returns whole years.

<details>
<summary>Hint 1</summary>

Subtract the years, then take one off if the birthday has not come yet this year.

</details>

## 3. Intermediate

Write `working_days_between(start, end)` that counts Monday to Friday days.

<details>
<summary>Hint 1</summary>

Loop with `timedelta(days=1)` and check `weekday() < 5`.

</details>

## 4. Intermediate

Add `cancel(title)` to `Planner`, then a test that a cancelled slot can be booked again.

<details>
<summary>Hint 1</summary>

Remove the appointment from the list; the sort order stays valid.

</details>

## 5. Intermediate

Write `weekly_dates(first, weeks)`, the same weekday for several weeks.

<details>
<summary>Hint 1</summary>

`timedelta(weeks=n)`.

</details>

## 6. Challenge

Add lunch (12:00 to 13:00) as a blocked time. Which two methods must learn about it?

<details>
<summary>Hint 1</summary>

`book` must refuse it, and `free_slots` must skip it.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

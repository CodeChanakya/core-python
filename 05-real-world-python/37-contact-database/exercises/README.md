# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Which line of the output shows the `UNIQUE` rule at work, and which shows `ON DELETE CASCADE`?

<details>
<summary>Hint 1</summary>

Section 2 and section 5.

</details>

## 2. Beginner

Write `rename_city(conn, old, new)` and return how many rows changed.

<details>
<summary>Hint 1</summary>

`cursor.rowcount` after an `UPDATE`.

</details>

## 3. Intermediate

Write `contacts_without_tags(conn)` using a `LEFT JOIN`.

<details>
<summary>Hint 1</summary>

A left join keeps contacts with no match; their `tag` is `NULL`.

</details>

## 4. Intermediate

Add a `birthday` column to a database that already has data. Which statement changes an existing table?

<details>
<summary>Hint 1</summary>

`ALTER TABLE ... ADD COLUMN`. Old rows get `NULL`.

</details>

## 5. Intermediate

Write `swap_cities(conn, a, b)` so both updates happen or neither does, even if `b` does not exist.

<details>
<summary>Hint 1</summary>

Raise inside `with conn:` and the first update is rolled back.

</details>

## 6. Challenge

Add `backup(book, path)` using `Connection.backup`. Why is copying the `.db` file while the program runs a bad idea?

<details>
<summary>Hint 1</summary>

A copy in the middle of a write can be half-written.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

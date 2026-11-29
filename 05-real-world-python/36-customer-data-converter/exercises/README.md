# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. For each of the six rejected rows, find the line of `from_row` that rejected it.

<details>
<summary>Hint 1</summary>

The message names the problem: age, email, date, duplicate id, missing id, short row.

</details>

## 2. Beginner

Write `pretty(text)` that re-formats any JSON text with two-space indent and sorted keys.

<details>
<summary>Hint 1</summary>

`json.loads`, then `json.dumps(indent=2, sort_keys=True)`.

</details>

## 3. Intermediate

Write `group_rows(rows, column)` that returns a dictionary of value to list of rows.

<details>
<summary>Hint 1</summary>

`dict.setdefault(key, [])`.

</details>

## 4. Intermediate

Add a `balance` column as a `Decimal`. What does the JSON hook do with it, and why not use `float`?

<details>
<summary>Hint 1</summary>

`0.1 + 0.2` is not `0.3` as a float.

</details>

## 5. Intermediate

Write `flatten(record)` so `{"a": {"b": 1}}` becomes `{"a.b": 1}`, ready for a CSV row.

<details>
<summary>Hint 1</summary>

A function that calls itself for each inner dictionary.

</details>

## 6. Challenge

Convert a CSV file of a million rows without holding them all in memory. Which functions must become generators?

<details>
<summary>Hint 1</summary>

`csv.reader` already reads one row at a time; write each good row as soon as it is checked.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

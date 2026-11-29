# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add a fifth row to `main()` with your own details, and one with a deliberate mistake.

<details>
<summary>Hint 1</summary>

A row is a dict with four keys, and every value is text.

</details>

## 2. Beginner

Write `safe_int(text, default=None)` that gives back the default instead of an error.

<details>
<summary>Hint 1</summary>

`try:` the conversion, `except ValueError:` return the default.

</details>

## 3. Beginner

Find three strings that `float()` accepts and `int()` does not, and one that both accept.

<details>
<summary>Hint 1</summary>

Try `"1e3"`, `"3.0"` and `"  7  "`.

</details>

## 4. Intermediate

Write `parse_money(text)` that accepts `"1,299.50"` with thousands commas.

<details>
<summary>Hint 1</summary>

Remove the commas before converting.

</details>

## 5. Intermediate

Add a `phone` field that must be exactly ten digits, and report it like the other fields.

<details>
<summary>Hint 1</summary>

`text.isdigit()` and `len(text)`.

</details>

## 6. Challenge

Write `parse_list("3, 5, x, 8")` returning the whole numbers and the pieces that were not numbers, both in order.

<details>
<summary>Hint 1</summary>

Split on commas, strip each piece, try to convert, and put it in one of two lists.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Append one more expense and print the file. How many header lines does it have?

<details>
<summary>Hint 1</summary>

`append_expense` writes the header only when the file is new.

</details>

## 2. Beginner

Write `count_words(path)` for any text file.

<details>
<summary>Hint 1</summary>

Loop over the file and add `len(line.split())`.

</details>

## 3. Intermediate

Add a `delete_by_category(path, category)` function that rewrites the file without that category. Write the test first.

<details>
<summary>Hint 1</summary>

Read, filter with a comprehension, write.

</details>

## 4. Intermediate

Write `copy_without_blank_lines(source, target)`.

<details>
<summary>Hint 1</summary>

Two files in one `with`: `with open(a) as src, open(b, "w") as dst:`.

</details>

## 5. Intermediate

Write `last_lines(path, count)`.

<details>
<summary>Hint 1</summary>

`splitlines()` then a negative slice. What should `count=0` return?

</details>

## 6. Challenge

Make `read_expenses` also report a duplicate line (same date, category and amount) as a problem.

<details>
<summary>Hint 1</summary>

Keep a set of tuples that you have already seen.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

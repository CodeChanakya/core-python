# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add your own snippet to `SNIPPETS` with a mistake you have made before, and see what Python says.

<details>
<summary>Hint 1</summary>

Each entry is `("label", "source text")`. Use `\n` for a new line.

</details>

## 2. Beginner

Write `is_valid(source)` that returns `True` or `False`.

<details>
<summary>Hint 1</summary>

It is one line using `check_source`.

</details>

## 3. Beginner

Find out what a comment is: add `# a comment` to a snippet and check that the verdict does not change.

<details>
<summary>Hint 1</summary>

A comment runs from `#` to the end of the line.

</details>

## 4. Intermediate

Write `reserved_words_in(text)` that lists the reserved words in a piece of text, in the order they first appear, with no repeats.

<details>
<summary>Hint 1</summary>

`keyword.iskeyword(word)` answers yes or no for one word.

</details>

<details>
<summary>Hint 2</summary>

Keep a list of the ones you have already seen.

</details>

## 5. Intermediate

Make `check_name` also reject names longer than 30 characters, with a message of your own.

<details>
<summary>Hint 1</summary>

Add one more `if` before the style check.

</details>

## 6. Challenge

Write `first_error_line(source)` that returns the line number of the first error, or `None`. Do not run the check twice.

<details>
<summary>Hint 1</summary>

`check_source` returns text such as `SyntaxError at line 2`.

</details>

<details>
<summary>Hint 2</summary>

Split from the right: `result.rsplit(" ", 1)`.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

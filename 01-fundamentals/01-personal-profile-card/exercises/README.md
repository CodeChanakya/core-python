# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Change every value in `main.py` to your own details.

<details>
<summary>Hint 1</summary>

Only the right-hand side of each `=` changes.

</details>

## 2. Beginner

Add a hobby fact and a `Hobby    : ...` line to the card.

<details>
<summary>Hint 1</summary>

Look at how the other lines are written inside `build_card`.

</details>

<details>
<summary>Hint 2</summary>

Keep the colons lined up. Count the spaces after the label.

</details>

## 3. Beginner

Print an empty line between the card and a closing message such as `Welcome aboard!`.

<details>
<summary>Hint 1</summary>

`print()` with nothing inside prints an empty line.

</details>

## 4. Intermediate

Print the age in months on its own line.

<details>
<summary>Hint 1</summary>

A year has 12 months. Multiply the age by 12.

</details>

## 5. Intermediate

Add a country and print the city line as `Pune, India`.

<details>
<summary>Hint 1</summary>

An f-string can hold two names: `f"{city}, {country}"`.

</details>

## 6. Challenge

Make a card for any list of (label, value) pairs, with every colon in the same column however long the labels are.

<details>
<summary>Hint 1</summary>

Find the longest label first with `max(len(label) ...)`.

</details>

<details>
<summary>Hint 2</summary>

`label.ljust(width)` pads a label with spaces on the right.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

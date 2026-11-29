# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add your own word to `slicing_tour()` and predict the output of each slice before you run it.

<details>
<summary>Hint 1</summary>

Count from zero. `word[1:4]` stops before 4.

</details>

## 2. Beginner

Write `initials(name)`: `"asha kumari verma"` gives `"A.K.V."`.

<details>
<summary>Hint 1</summary>

Split the name into words and take the first letter of each.

</details>

## 3. Beginner

Add a slug for a title with an accented letter, such as "Café". What happens? Why?

<details>
<summary>Hint 1</summary>

`[^a-z0-9]` only allows plain ASCII letters.

</details>

## 4. Intermediate

Write `truncate(text, limit)` that ends in `...` when it cuts something, and never returns more than `limit` characters.

<details>
<summary>Hint 1</summary>

Short text is returned as it is.

</details>

<details>
<summary>Hint 2</summary>

Keep `limit - 3` characters, then add the dots.

</details>

## 5. Intermediate

Make `format_receipt` accept a currency symbol and show it in front of every amount.

<details>
<summary>Hint 1</summary>

An f-string can hold a name: `f"{symbol}{amount}"`. Mind the width.

</details>

## 6. Challenge

Write `caesar(text, shift)`: shift every letter along the alphabet, keep case, leave other characters, and make `caesar(caesar(t, 7), -7)` give `t` back.

<details>
<summary>Hint 1</summary>

`ord(ch)` is the number of a character, `chr(n)` goes back.

</details>

<details>
<summary>Hint 2</summary>

Use `% 26` to wrap around from z to a.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add a contact with a number but no city and print the entry.

<details>
<summary>Hint 1</summary>

The default city is `"Unknown"`.

</details>

## 2. Beginner

Write `word_counts(text)` that counts words ignoring case and punctuation.

<details>
<summary>Hint 1</summary>

`counts.get(word, 0) + 1`.

</details>

## 3. Intermediate

Print the contacts in alphabetical order of their cities, and within a city in alphabetical order of names.

<details>
<summary>Hint 1</summary>

`sorted(by_city(book).items())`.

</details>

## 4. Intermediate

Write `invert(mapping)` that swaps keys and values, collecting repeated values into lists.

<details>
<summary>Hint 1</summary>

`setdefault(value, []).append(key)`.

</details>

## 5. Intermediate

Write `most_common(counts)` that breaks ties alphabetically.

<details>
<summary>Hint 1</summary>

Sort by `(-count, key)` and take the first.

</details>

## 6. Challenge

Save the book to JSON text with `json.dumps` and load it back with `json.loads`. Write a test that the round trip changes nothing.

<details>
<summary>Hint 1</summary>

`import json`. A dict of strings survives the trip unchanged.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

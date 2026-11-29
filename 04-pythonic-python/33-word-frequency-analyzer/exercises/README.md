# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Why is "the" missing from section 1 but present in the second line of it?

<details>
<summary>Hint 1</summary>

Look at `STOP_WORDS` and the `skip_stop_words` argument.

</details>

## 2. Beginner

Write `anagram_groups(words)` that groups words made of the same letters.

<details>
<summary>Hint 1</summary>

Sorted letters make a key: "listen" and "silent" share it.

</details>

## 3. Intermediate

Write `top_per_letter(text)` returning the most common word for each starting letter.

<details>
<summary>Hint 1</summary>

Go through a sorted list so ties are stable.

</details>

## 4. Intermediate

Change `word_pairs` into word triples. Which `itertools` tool replaces `pairwise` when the group is bigger than two?

<details>
<summary>Hint 1</summary>

Python 3.12 has no `triplewise`; try `zip` with `islice`.

</details>

## 5. Intermediate

Write `sliding_sums(numbers, size)`, the sum of each window of neighbouring numbers.

<details>
<summary>Hint 1</summary>

`zip(*(islice(numbers, i, None) for i in range(size)))`.

</details>

## 6. Challenge

Compare `Counter.most_common` with sorting by hand. Which breaks ties in a way you cannot predict, and why does the code here sort itself?

<details>
<summary>Hint 1</summary>

Equal counts keep insertion order in `most_common`.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Change the banner text and width in `main.py`, then change the border to `#`.

<details>
<summary>Hint 1</summary>

`make_banner` has a `border` parameter. Pass it by name: `border="#"`.

</details>

## 2. Beginner

Write `greet_many`: it takes a list of names and returns one greeting per name, one per line.

<details>
<summary>Hint 1</summary>

`"\n".join(...)` puts a newline between items.

</details>

<details>
<summary>Hint 2</summary>

Build the pieces with `[f"..." for name in names]`.

</details>

## 3. Beginner

Write `boxed`: a banner with a border on all four sides.

<details>
<summary>Hint 1</summary>

The middle line is `"* " + text + " *"`. The top and bottom are as long as the middle.

</details>

## 4. Intermediate

Add Tamil to `GREETINGS`, using the word "Vanakkam", and greet someone in it.

<details>
<summary>Hint 1</summary>

A dictionary entry is `"key": "value",`.

</details>

## 5. Intermediate

Write `shout`: capitals and an exclamation mark, but not two exclamation marks if there already is one.

<details>
<summary>Hint 1</summary>

`text.upper()` and `text.endswith("!")`.

</details>

## 6. Challenge

Make `print("A", "B", "C", sep=...)` print each on its own line without a loop.

<details>
<summary>Hint 1</summary>

What character does `sep` have to be?

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `./run.sh` with no option and use the ATM yourself at the keyboard. Try every wrong thing you can think of.

<details>
<summary>Hint 1</summary>

The PIN is 4321.

</details>

## 2. Beginner

Write `notes_for(amount)`: how many 100-rupee notes make `amount`, and an error if it does not divide evenly.

<details>
<summary>Hint 1</summary>

`amount % 100` is the left-over.

</details>

## 3. Beginner

Change `OPENING_BALANCE` and `WITHDRAW_LIMIT`, and predict which tests fail before you run them.

<details>
<summary>Hint 1</summary>

Only the tests whose numbers depend on them.

</details>

## 4. Intermediate

Keep a list of what happened ("Deposited 500"), and write `mini_statement(history, count=3)`: the last few, newest first.

<details>
<summary>Hint 1</summary>

`history[-count:]` takes the last few. `reversed(...)` flips them.

</details>

## 5. Intermediate

Add a fifth menu option: change PIN. It must ask for the old one and the new one twice.

<details>
<summary>Hint 1</summary>

`PIN` is a constant. Keep the current PIN in a variable instead.

</details>

<details>
<summary>Hint 2</summary>

Add tests before the code.

</details>

## 6. Challenge

Write `ask_number(read, prompt, tries=3)`: keep asking until the person types a whole number, give up after `tries` goes and return `None`.

<details>
<summary>Hint 1</summary>

A `for` loop over `range(tries)`, a `try` inside it, and `return` as soon as it works.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

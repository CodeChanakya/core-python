# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. List every command line in it that returns exit code 1 and every one that returns exit code 2. What is the difference?

<details>
<summary>Hint 1</summary>

2 is a wrong command line; 1 is a good command line that could not be carried out.

</details>

## 2. Beginner

Write a `percent` argument type that accepts 0 to 100, and a small parser that uses it.

<details>
<summary>Hint 1</summary>

Raise `argparse.ArgumentTypeError` with a clear message.

</details>

## 3. Intermediate

Pull the level choice out of `setup_logging` into a pure function `level_for(verbosity, quiet)` and test it.

<details>
<summary>Hint 1</summary>

A function with no side effects is the easiest kind to test.

</details>

## 4. Intermediate

Add an `edit ID --title ... --due ...` command with tests. Which parts of `argparse` do you reuse?

<details>
<summary>Hint 1</summary>

`task_id`, `parse_date` and `set_defaults(func=...)`.

</details>

## 5. Intermediate

Write a logging `Handler` that stores messages in a list. Use it to test that `add` logs "added task".

<details>
<summary>Hint 1</summary>

Override `emit(self, record)` and use `record.getMessage()`.

</details>

## 6. Challenge

Add `export --format csv|json` that writes the tasks to standard output. Which earlier program helps?

<details>
<summary>Hint 1</summary>

Program 36 has the `csv` and `json` code.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

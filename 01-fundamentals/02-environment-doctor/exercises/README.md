# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `python3 --version` and `pip --version` in your terminal and compare with what the doctor says.

<details>
<summary>Hint 1</summary>

If `pip` is not found, try `python3 -m pip --version`.

</details>

## 2. Beginner

Add a fourth check that text output uses UTF-8.

<details>
<summary>Hint 1</summary>

`sys.stdout.encoding` holds the name.

</details>

<details>
<summary>Hint 2</summary>

Different spellings exist: `utf-8`, `UTF-8`, `utf8`.

</details>

## 3. Beginner

Change `MINIMUM` to `(3, 99)` and run the program. Read the advice, then change it back.

<details>
<summary>Hint 1</summary>

It is near the top of `env_doctor.py`.

</details>

## 4. Intermediate

Write a function that checks any list of module names and returns the ones that are missing.

<details>
<summary>Hint 1</summary>

A loop with a condition, or a list built in one line with `[... for ... if ...]`.

</details>

## 5. Intermediate

Add a one-line summary such as `2/3 ok` for a status bar.

<details>
<summary>Hint 1</summary>

`sum(1 for c in checks if c.ok)` counts the passes.

</details>

## 6. Challenge

Add a check that the program is running inside a virtual environment, and decide whether that should count as a failure.

<details>
<summary>Hint 1</summary>

Inside a venv, `sys.prefix` differs from `sys.base_prefix`.

</details>

<details>
<summary>Hint 2</summary>

Think about students who have not created a venv yet. A warning may be kinder than a failure.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `python3 -m mypy --strict src/ledger` and `python3 -m ruff check src`. Then change one `-> Cents` in `model.py` to `-> str` and run mypy again. Read the code in brackets.

<details>
<summary>Hint 1</summary>

The code in `[...]` at the end of each message tells you which rule fired.

</details>

## 2. Beginner

Write `average(values)` and `percent_change(old, new)` with full hints. Both return `float | None`. Check them with `mypy --strict`.

<details>
<summary>Hint 1</summary>

An empty list and an `old` of zero both have no answer.

</details>

## 3. Intermediate

Write two generic functions with the 3.12 syntax: `chunks[T]` (split a list into pieces of a given size) and `unique[T]` (remove duplicates, keep the order).

<details>
<summary>Hint 1</summary>

`def unique[T: Hashable](...)`: a set needs hashable items.

</details>

## 4. Intermediate

Add `"T20"` (no `print` in library code) to the `ruff` rules. Which files complain? Decide for each whether to fix it or ignore it, and write down why.

<details>
<summary>Hint 1</summary>

`main.py` prints on purpose. A per-file ignore goes in `[tool.ruff.lint.per-file-ignores]`.

</details>

## 5. Intermediate

Write `parse_row(raw)` that checks a `dict[str, str]` and returns a `TypedDict` whose `kind` is `Literal["income", "expense"]`.

<details>
<summary>Hint 1</summary>

`mypy` must be able to see that you checked `kind` before you return it.

</details>

## 6. Challenge

Make `tests/` pass `mypy --strict` too, and add it to `run_mypy` in the quality test. What do fixtures need? Then add one deliberate type error to a test and watch the gate fail.

<details>
<summary>Hint 1</summary>

Every function needs `-> None` or a return type, and fixtures return real types.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

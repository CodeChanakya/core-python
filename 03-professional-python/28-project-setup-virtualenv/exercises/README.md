# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Change `REQUIREMENTS` in `main.py` so that `Flask_SQLAlchemy>=3.0` becomes `==3.0.5`. Which output lines change?

<details>
<summary>Hint 1</summary>

Section 1 and section 3 both depend on it.

</details>

## 2. Beginner

Write `newest(versions)` returning the highest version text, compared as numbers.

<details>
<summary>Hint 1</summary>

`max(versions, key=version_tuple)`.

</details>

## 3. Intermediate

Write `pin_all(requirements, installed)` that pins everything that is installed to its installed version.

<details>
<summary>Hint 1</summary>

`namedtuple._replace` makes a changed copy.

</details>

## 4. Intermediate

Add a rule to `parse_line` for lines that start with `-r` (an include of another file), and report them as "not supported" instead of a bad line.

<details>
<summary>Hint 1</summary>

Write the test first.

</details>

## 5. Intermediate

Write `merge_requirements(first, second)` where the second text wins on a clash.

<details>
<summary>Hint 1</summary>

A dict keyed by name does the merging for you.

</details>

## 6. Challenge

Follow the README's real `pip` steps on your own computer: create `.venv`, activate it, install a package, run `pip freeze`, and read the result with `parse_text`.

<details>
<summary>Hint 1</summary>

`pip freeze` writes `name==version` lines, which `parse_text` understands.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

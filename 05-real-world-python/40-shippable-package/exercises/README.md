# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. In section 4, name the three files in the `.dist-info` folder that every wheel needs, and say what each is for.

<details>
<summary>Hint 1</summary>

`METADATA` describes the package, `WHEEL` describes the wheel, `RECORD` lists every file with its hash.

</details>

## 2. Beginner

Write `bump(version, part)` for plain `X.Y.Z` strings, without using the `Version` class.

<details>
<summary>Hint 1</summary>

`re.fullmatch` and three integers.

</details>

## 3. Intermediate

Write `parse_entry_points(data)` that turns `[project.scripts]` into `(command, module, function)` tuples and rejects bad targets.

<details>
<summary>Hint 1</summary>

Use the same `module:function` pattern as `ENTRY_OK`.

</details>

## 4. Intermediate

Make `build_wheel` also write `top_level.txt` (the names of the packages), and add a test. Where is it read by tools?

<details>
<summary>Hint 1</summary>

It is one line per package, in the `.dist-info` folder.

</details>

## 5. Intermediate

Write `python_ok(spec, version)` for `>=`, `>`, `<=` and `<`, comma separated.

<details>
<summary>Hint 1</summary>

Compare tuples of integers, cut to the length of the wanted version.

</details>

## 6. Challenge

Add an "editable" install: instead of copying files, write a `.pth` file in the target that points at `src/`. Why does an edit to the source show up immediately?

<details>
<summary>Hint 1</summary>

Python adds every line of a `.pth` file to `sys.path` at start-up.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

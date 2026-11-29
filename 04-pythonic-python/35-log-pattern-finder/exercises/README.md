# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. The log has three damaged lines. Name the reason for each, and say which check (regex or `strptime`) caught it.

<details>
<summary>Hint 1</summary>

Look at line 5, then the month-32 line, then the lower-case `info`.

</details>

## 2. Beginner

Write `find_emails(text)` that returns every e-mail address in a string.

<details>
<summary>Hint 1</summary>

Reuse the shape of `EMAIL` in `patterns.py`.

</details>

## 3. Intermediate

Write `parse_duration("1h 30m 15s")` that returns seconds. Every part is optional.

<details>
<summary>Hint 1</summary>

Named groups with `?` after each part, then `match[name] or 0`.

</details>

## 4. Intermediate

Make `LINE` accept lower-case levels such as `info`, and add a test. What else must change in `parse_line`?

<details>
<summary>Hint 1</summary>

`re.IGNORECASE`, and `Level[...]` needs the upper-case name.

</details>

## 5. Intermediate

Write `bursts(times, seconds)` that groups times each within `seconds` of the one before.

<details>
<summary>Hint 1</summary>

Compare with the last time of the last group.

</details>

## 6. Challenge

Try to make the regular expression reject month 13 and day 32 by itself. How long does it get, and why is `strptime` the better check?

<details>
<summary>Hint 1</summary>

A pattern cannot know how many days February has.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

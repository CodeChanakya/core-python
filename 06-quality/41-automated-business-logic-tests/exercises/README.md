# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `./run.sh --test`. Find the test names made by one `parametrize` (they end in `[...]`). Which test id has the text `half-up` in it?

<details>
<summary>Hint 1</summary>

Use the verbose output. The text in brackets is the `ids` list.

</details>

## 2. Beginner

Write `loyalty_discount(subtotal, points)`: 0% under 100 points, 5% from 100, 10% from 500. Test every boundary with `parametrize`.

<details>
<summary>Hint 1</summary>

Test 99, 100, 499 and 500: bugs live on the boundaries.

</details>

## 3. Intermediate

Write `latest_receipt(folder)` that returns the highest-numbered receipt file name. Test it with a fixture built on `tmp_path`.

<details>
<summary>Hint 1</summary>

Create the files in the fixture, including one that is not a receipt.

</details>

## 4. Intermediate

Add a test that proves the 5.99 shipping charge is not taxed, using a region with a tax rate above zero. Then change `checkout.py` to tax shipping and watch it fail.

<details>
<summary>Hint 1</summary>

Compare the invoice tax with goods x rate.

</details>

## 5. Intermediate

Write `split_evenly(total, people)`: split an amount into cents so the parts add up exactly. 10.00 between 3 gives 3.34, 3.33, 3.33.

<details>
<summary>Hint 1</summary>

Work in whole cents, then use `divmod`.

</details>

## 6. Challenge

Add a `--region` command-line option in `conftest.py` with `pytest_addoption`, and a fixture that returns it. Run the tax tests for one region with `pytest --region NY`.

<details>
<summary>Hint 1</summary>

`request.config.getoption("--region")` reads it back.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

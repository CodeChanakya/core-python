# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add a fourth department with two people and print the company payroll before and after.

<details>
<summary>Hint 1</summary>

`acme.add_department(Department(...))`.

</details>

## 2. Beginner

Add a `find` for the whole company: `company.find_employee(name)` returning the person and the department name.

<details>
<summary>Hint 1</summary>

Loop over the departments and use `name in department`.

</details>

## 3. Intermediate

Write `top_earners(department, count)` that returns the best paid people.

<details>
<summary>Hint 1</summary>

`sorted(department, key=..., reverse=True)[:count]`: a department can be looped over.

</details>

## 4. Intermediate

Write `salary_report(department)` returning aligned text lines and a total.

<details>
<summary>Hint 1</summary>

Use f-string width and `,` formatting as in Program 8.

</details>

## 5. Intermediate

Write `merge_departments(first, second, new_name)` that refuses duplicate names.

<details>
<summary>Hint 1</summary>

`add` already raises `DuplicateEmployeeError`.

</details>

## 6. Challenge

Make an `Intern` that is an `Employee` with a fixed salary of 15,000 and no raises. Which methods do you override?

<details>
<summary>Hint 1</summary>

Program 26 covers inheritance. Read it, then return here.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.

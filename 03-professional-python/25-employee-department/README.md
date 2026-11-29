# 25 · Employee and Department

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: objects that hold other objects (composition, "has-a"), several classes working together, `__len__` / `__iter__` / `__contains__`, a class that manages a collection, shared references, moving objects between containers.

---

## The problem

A company is not one object. It has departments, a department has employees, an employee has a salary and a role. Real programs are made of objects like these, each holding or using others. The relationship "a department **has** employees" is called **composition**, and it is how most real designs are built.

This program builds three small classes: `Employee`, `Department` and `Company`. A department adds, removes and finds employees, works out payroll and averages, gives raises, and behaves like a collection (`len(dept)`, `"Asha" in dept`, `for person in dept`). The company moves a person from one department to another without ever copying them.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-25.svg"><img alt="Flow of Program 25, Employee and Department, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-25.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A company org chart: the company holds departments, each department holds people, and moving a person means lifting the same person from one box and placing them in another. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Composition models has-a relationships: a Department owns a list of Employees and exposes a collection interface via __len__, __iter__ and __contains__. Objects are shared by reference, so moving an object preserves its identity. |

<details>
<summary>Text version of the flow</summary>

1. **People built as objects** (input): Employee("Asha", "developer", 90000) and its friends. (`main.py`)
2. **A department holds a list of them** (work): add, find and remove manage the group, and a department can be looped over. (`company.py`)
3. **Rules at each level** (check): No duplicate names, no negative raises, no empty averages. (`company.py`)
4. **Move, do not copy** (store): transfer removes the object from one list and adds the same object to another. (`company.py`)
5. **Totals that stay consistent** (result): Headcount and payroll are the same before and after a transfer. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Builds a company of three departments and runs a quarter of changes. |
| 2 | [`src/company.py`](src/company.py) | Read `Employee`, then `Department`, then `Company`: each uses the one before. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_company.py`](tests/test_company.py) | Per-class tests, and tests for the way the classes work together. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
Departments: ['Engineering', 'HR', 'Sales']
Headcount: 6 | payroll: 435,000
   Engineering (3 people, payroll 240,000)
   HR (1 person, payroll 60,000)
   Sales (2 people, payroll 135,000)

Looking inside Engineering
   people: 3 | Asha in it? True | Zed in it? False
   names : ['Asha', 'Bilal', 'Chitra']
   average salary: 80000.0
   highest paid  : Asha (developer, 90,000)
   by role       : {'developer': ['Asha', 'Bilal'], 'tester': ['Chitra']}
   repr          : Employee('Chitra', 'tester', 70000)

A 10% raise for Engineering costs 24,000 a month more
   Asha now earns 99,000

Chitra moved to Sales.
   Same object in the new place? True
   Engineering: 2 | Sales: 3
   Company headcount is still 6

Things that are refused:
   duplicate : Dev is already in Sales
   not found : Nobody is not in Engineering
   no such department: no department called Legal
   transfer clash: Esha is already in HR
   Esha is still in Sales: True | headcount: 7

An empty department: Legal (0 people, payroll 0) | highest paid: None
```

## What happens when you run it

1. `Department("Engineering", [Employee(...), ...])` stores the employees in a private list. `Department("Sales")` gets its own empty list, because the default is `None`, not `[]`.
2. `len(engineering)` calls `Department.__len__`. `"Asha" in engineering` calls `__contains__`. A `for` loop over the department calls `__iter__`. The class behaves like a collection without being a list.
3. `give_everyone_a_raise(10)` loops over the employees and calls each one's `give_raise`. Each salary is `salary * 110 // 100`, so there are no decimals.
4. `acme.transfer("Chitra", "Engineering", "Sales")` removes the Chitra **object** from one list and appends **the same object** to the other, which `is chitra` proves.
5. If the target already has that name, the person is put back before the error is raised, so a failed transfer loses nobody.

## "Is-a" and "has-a"

| Relationship | Example | How it is written |
|---|---|---|
| **has-a** (composition) | A department has employees | The department holds employees in an attribute |
| **is-a** (inheritance) | A manager is an employee | `class Manager(Employee):` (Program 26) |

Prefer "has-a" when in doubt. It is simpler to change later.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `self._employees = []` | A list owned by this department, made fresh in `__init__`. |
| `employees=None` then `employees or []` | The safe way to take an optional list: no shared default. |
| `__len__` | What `len(x)` calls. |
| `__iter__` | What `for p in x` calls. It should return an iterator, here `iter(self._employees)`. |
| `__contains__` | What `item in x` calls. |
| `x is y` | True when both names refer to the **same object**. Different from `==`. |
| `salary * 110 // 100` | Integer arithmetic: multiply first, then divide and drop the remainder. |
| `raise ... from None` | Raise a new error and hide the old one, so users see only the message you wrote. |
| `class A(LookupError)` | A new error that is a kind of `LookupError`, caught by anything that catches `LookupError`. |
| `list(first) + list(second)` | Looping over a department gives employees; `list(...)` turns it into a real list. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `employees=None` to `employees=[]` | Every department created without a list shares one list. The "no shared people" test fails. |
| Remove the `try` and the `source.add(employee)` in `transfer` | A clashing transfer loses the person. The "puts the person back" test fails. |
| Copy the employee in `transfer` | Identity is lost: other code that held the original now has a stale copy. |
| Remove `__iter__` | `for person in department` and `sorted(department)` raise `TypeError: 'Department' object is not iterable`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `asha.salry` | `AttributeError: 'Employee' object has no attribute 'salry'` (3.12 adds "Did you mean: 'salary'?") |
| A list default in `__init__` | Departments quietly share people |
| The same object in two lists, then changed in one | The change appears in both: often a surprise |
| `if "Asha" in department` without `__contains__` | Falls back to iterating, comparing each person to the text, and is always `False` |
| Returning the internal list from a method | Callers can change your private data |

## Tests

27 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `EmployeeTest` | Fields, bad values, a raise, rounding down, a negative raise, `str` and `repr`. |
| `DepartmentTest` | `len`, iteration and `in`, payroll, averages, ties, duplicates, find and not-found, remove returning the same object, grouping, a group raise and no shared lists. |
| `CompanyTest` | Totals, lookups, duplicate departments, transfers moving the same object, a clash putting the person back and unknown people. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (27 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 26, the Vehicle Hierarchy, uses inheritance: a new class that starts as a copy of another and changes only what is different.

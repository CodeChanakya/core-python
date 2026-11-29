<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="Core Python by CodeChanakya" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="Python 3.12 or newer" src="https://img.shields.io/badge/Python-3.12%2B-B83A0E">
  <img alt="Programs ready" src="https://img.shields.io/badge/programs%20ready-10%20of%2051-0F766E">
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-0E1726">
  <a href="https://github.com/codechanakya/core-python/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/codechanakya/core-python/actions/workflows/ci.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="https://codechanakya.github.io/core-python/"><b>Browse the site</b></a> &nbsp;·&nbsp;
  <a href="https://codechanakya.github.io/core-python/flows.html"><b>Flow gallery</b></a> &nbsp;·&nbsp;
  <a href="https://codespaces.new/codechanakya/core-python"><b>Open in Codespaces</b></a>
</p>

---

**Core Python** is a set of 51 Python programs for learners, from a first `print()` to a concurrent order-processing system. Each program has a reading order, a sample run, unit tests, exercises you attempt before you open the solution, and files with one planted bug so you meet error messages on your own terms.

It follows a fixed path: smallest building block first, then the next idea that depends on it, until you can design, write and test a small system yourself.

> **Status:** Phase 1 (Programs 1 to 10) is ready. The rest are planned and appear below as they are built. Every ready program lists the Python versions and platform it was run on. No program needs anything beyond Python itself, so there is nothing to install for the first 28.

## Start here

1. Install Python 3.12 or newer, and check it with `python3 --version` (on Windows, `py --version`). Program 2 is a doctor that checks the rest.
2. Clone this repository.
3. Run the first program:

```bash
cd 01-fundamentals/01-personal-profile-card
./run.sh --check
```

You should see the profile card and then `OK: output matches expected-output.txt`.

On Windows, use Git Bash or WSL for the `run.sh` scripts, or run the one `py` command written in each program's README.

## The roadmap

```mermaid
flowchart LR
    P1["01 Fundamentals"] --> P2["02 Core Programming"]
    P2 --> P3["03 Professional Python"]
    P3 --> P4["04 Pythonic Python"]
    P4 --> P5["05 Real-World Python"]
    P5 --> P6["06 Quality"]
    P6 --> P7["07 Concurrency"]
    P7 --> C["Capstones"]
```

Each phase ends with a project that uses everything taught before it. Frameworks come only after the Python foundation is solid.

<!--gallery-->
## See every program as a picture

Each ready program has a flow diagram in three layers: a story in everyday words, the numbered steps with the file where each one happens, and a note for experienced developers. The same picture sits at the top of every program README and on the [flow gallery](https://codechanakya.github.io/core-python/flows.html).

<table>
  <tr>
    <td align="center" valign="top"><a href="01-fundamentals/01-personal-profile-card"><img alt="Flow of Program 01, Personal Profile Card, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-01.svg" width="290"></a><br><b>01 · Personal Profile Card</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/02-environment-doctor"><img alt="Flow of Program 02, Environment Doctor, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-02.svg" width="290"></a><br><b>02 · Environment Doctor</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/03-welcome-banner-builder"><img alt="Flow of Program 03, Welcome Banner Builder, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-03.svg" width="290"></a><br><b>03 · Welcome Banner Builder</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="01-fundamentals/04-syntax-checker"><img alt="Flow of Program 04, Syntax Checker, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-04.svg" width="290"></a><br><b>04 · Syntax Checker</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/05-employee-salary-calculator"><img alt="Flow of Program 05, Employee Salary Calculator, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-05.svg" width="290"></a><br><b>05 · Employee Salary Calculator</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/06-money-handling-mini-lab"><img alt="Flow of Program 06, Money Handling Mini-Lab, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-06.svg" width="290"></a><br><b>06 · Money Handling Mini-Lab</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="01-fundamentals/07-electricity-bill-generator"><img alt="Flow of Program 07, Electricity Bill Generator, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-07.svg" width="290"></a><br><b>07 · Electricity Bill Generator</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/08-text-formatting-toolkit"><img alt="Flow of Program 08, Text Formatting Toolkit, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-08.svg" width="290"></a><br><b>08 · Text Formatting Toolkit</b></td>
    <td align="center" valign="top"><a href="01-fundamentals/09-form-data-cleaner"><img alt="Flow of Program 09, Form Data Cleaner, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-09.svg" width="290"></a><br><b>09 · Form Data Cleaner</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="01-fundamentals/10-atm-menu-simulation"><img alt="Flow of Program 10, ATM Menu Simulation, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-10.svg" width="290"></a><br><b>10 · ATM Menu Simulation</b></td>
  </tr>
</table>

Colour code: slate is input, teal is work, amber is a check, violet is stored data, orange is the result you see.
<!--/gallery-->

## All programs

<details open>
<summary><b>Phase 01 · Fundamentals</b> (10 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 01 | [Personal Profile Card](01-fundamentals/01-personal-profile-card) | Interpreter, print(), Variables | Ready |
| 02 | [Environment Doctor](01-fundamentals/02-environment-doctor) | Installation, sys, pip | Ready |
| 03 | [Welcome Banner Builder](01-fundamentals/03-welcome-banner-builder) | Scripts, Functions, f-strings | Ready |
| 04 | [Syntax Checker](01-fundamentals/04-syntax-checker) | Indentation, Comments, compile() | Ready |
| 05 | [Employee Salary Calculator](01-fundamentals/05-employee-salary-calculator) | Variables, Constants, Integers | Ready |
| 06 | [Money Handling Mini-Lab](01-fundamentals/06-money-handling-mini-lab) | Data types, Decimal, Rounding | Ready |
| 07 | [Electricity Bill Generator](01-fundamentals/07-electricity-bill-generator) | Operators, divmod, min / max | Ready |
| 08 | [Text Formatting Toolkit](01-fundamentals/08-text-formatting-toolkit) | Strings, Slicing, Formatting | Ready |
| 09 | [Form Data Cleaner](01-fundamentals/09-form-data-cleaner) | Type casting, int / float / bool | Ready |
| 10 | [ATM Menu Simulation](01-fundamentals/10-atm-menu-simulation) | input(), Validation, Menus | Ready |

</details>

<details>
<summary><b>Phase 02 · Core Programming</b> (10 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 11 | Grade Calculator | if / elif / else, match | Planned |
| 12 | Number Pattern Printer | for / while, break / continue | Planned |
| 13 | Student Marks Analyzer | Lists, Slicing | Planned |
| 14 | Coordinate Planner | Tuples, Unpacking | Planned |
| 15 | Unique Visitors Tracker | Sets, Set algebra | Planned |
| 16 | Phone Book | Dictionaries, get / items | Planned |
| 17 | Data Cleaning with Comprehensions | List comprehensions, Dict and set comprehensions | Planned |
| 18 | Reusable Tax Functions | Functions, Arguments, Return values | Planned |
| 19 | Sorting Toolkit | Lambda, sorted / key | Planned |
| 20 | Scope and Closures Lab | LEGB, global / nonlocal | Planned |

</details>

<details>
<summary><b>Phase 03 · Professional Python</b> (8 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 21 | Unit Converter Package | Modules, Packages, import | Planned |
| 22 | Expense File Manager | File handling, with open | Planned |
| 23 | Safe Calculator | try / except, Custom exceptions | Planned |
| 24 | Bank Account | Classes, Encapsulation | Planned |
| 25 | Employee and Department | Objects, Composition | Planned |
| 26 | Vehicle Hierarchy | Inheritance, super() | Planned |
| 27 | Payment Methods | Polymorphism, Duck typing | Planned |
| 28 | Project Setup with Virtual Environments | venv, pip, requirements | Planned |

</details>

<details>
<summary><b>Phase 04 · Pythonic Python</b> (7 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 29 | Lazy Number Streams | Iterators, Generators | Planned |
| 30 | Timing and Logging Decorators | Decorators, functools | Planned |
| 31 | Resource Manager | Context managers, with | Planned |
| 32 | Typed Product Catalogue | dataclasses, Type hints, Enum | Planned |
| 33 | Word Frequency Analyzer | collections, itertools | Planned |
| 34 | Appointment Planner | datetime, pathlib | Planned |
| 35 | Log Pattern Finder | Regular expressions | Planned |

</details>

<details>
<summary><b>Phase 05 · Real-World Python</b> (5 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 36 | Customer Data Converter | JSON, CSV | Planned |
| 37 | Contact Database | SQLite, Transactions | Planned |
| 38 | Weather API Client | HTTP, Local fake server | Planned |
| 39 | Command-Line Task Tracker | argparse, logging | Planned |
| 40 | Shippable Package | pyproject.toml, Packaging | Planned |

</details>

<details>
<summary><b>Phase 06 · Quality</b> (3 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 41 | Automated Business Logic Tests | pytest, Fixtures, parametrize | Planned |
| 42 | Payment Service with Test Doubles | Mocking, Dependency injection | Planned |
| 43 | Typed and Linted Project | mypy, ruff | Planned |

</details>

<details>
<summary><b>Phase 07 · Concurrency</b> (3 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 44 | Background Report Generator | Threads, ThreadPoolExecutor | Planned |
| 45 | Async Web Fetcher | asyncio, await | Planned |
| 46 | Parallel Data Processing | multiprocessing | Planned |

</details>

<details>
<summary><b>Capstones</b> (5 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 47 | Enterprise Banking System | SQLite, Transactions, Tests | Planned |
| 48 | E-commerce Order Management | Dataclasses, Strategy, Tests | Planned |
| 49 | Employee Management System | CRUD, datetime, Tests | Planned |
| 50 | Concurrent Order Processing System | asyncio, Thread safety | Planned |
| 51 | Library Management System | Solo build, Grading rubric | Planned |

</details>

## Inside every program

Open one program and you know where everything is in all of them:

```text
01-personal-profile-card/
├── README.md             problem, flow picture, how to run
├── run.sh                one command, no setup  (--check, --test, --solutions)
├── src/                  the program, in reading order
├── tests/                unit tests, written with unittest from the standard library
├── expected-output.txt   what a correct run prints
├── exercises/            six tasks with progressive hints, no solutions
├── broken/               three files with one deliberate bug each, and their real messages
└── solutions/            worked answers to three exercises, with their own tests
```

## How to work through a program

1. Read the README's **problem** and look at the flow picture. Do not open the code yet.
2. Run `./run.sh --check` and read `expected-output.txt` next to the code until every line makes sense.
3. Read the tests. A test is a sentence about what the code must do.
4. Do the exercises, running `./run.sh --test` after every change.
5. Run the files in `broken/` and say what is wrong before you read the explanation.
6. Only then open `solutions/`.

## How to know you have learned something

Reading a program does not count. Each topic moves up a level only when your own code shows it.

| Level | Name | You can... |
|---|---|---|
| 1 | Understood | explain the concept in your own words |
| 2 | Applied | write a program that uses it |
| 3 | Connected | combine it with what you learned earlier |
| 4 | Mastered | solve a new problem alone, explain your design choices and test the result |

## Check everything

```bash
./scripts/check-all.sh              # every program's output against expected-output.txt
./scripts/check-all.sh --test       # every program's unit tests
./scripts/check-all.sh --solutions  # the tests of every solution
```

The same three commands run in GitHub Actions on Python 3.12 and 3.13.

## About

Built by **CodeChanakya** · [codechanakya.github.io](https://codechanakya.github.io/)

Released under the [MIT License](LICENSE).

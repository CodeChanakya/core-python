<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="Core Python by CodeChanakya" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="Python 3.12 or newer" src="https://img.shields.io/badge/Python-3.12%2B-B83A0E">
  <img alt="Programs ready" src="https://img.shields.io/badge/programs%20ready-51%20of%2051-0F766E">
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

> **Status:** All 51 programs in all 8 phases are ready, so the course is complete. Every ready program lists the Python versions and platform it was run on. Programs 1 to 40 need nothing beyond Python itself. From Phase 6 on, the tests use `pytest` (Phase 7 needs nothing else), and Program 43 uses `mypy` and `ruff`: install them once with `python3 -m pip install -r requirements-dev.txt`.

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
    <td align="center" valign="top"><a href="02-core-programming/11-grade-calculator"><img alt="Flow of Program 11, Grade Calculator, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-11.svg" width="290"></a><br><b>11 · Grade Calculator</b></td>
    <td align="center" valign="top"><a href="02-core-programming/12-number-pattern-printer"><img alt="Flow of Program 12, Number Pattern Printer, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-12.svg" width="290"></a><br><b>12 · Number Pattern Printer</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="02-core-programming/13-student-marks-analyzer"><img alt="Flow of Program 13, Student Marks Analyzer, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-13.svg" width="290"></a><br><b>13 · Student Marks Analyzer</b></td>
    <td align="center" valign="top"><a href="02-core-programming/14-coordinate-planner"><img alt="Flow of Program 14, Coordinate Planner, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-14.svg" width="290"></a><br><b>14 · Coordinate Planner</b></td>
    <td align="center" valign="top"><a href="02-core-programming/15-unique-visitors-tracker"><img alt="Flow of Program 15, Unique Visitors Tracker, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-15.svg" width="290"></a><br><b>15 · Unique Visitors Tracker</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="02-core-programming/16-phone-book"><img alt="Flow of Program 16, Phone Book, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-16.svg" width="290"></a><br><b>16 · Phone Book</b></td>
    <td align="center" valign="top"><a href="02-core-programming/17-data-cleaning-comprehensions"><img alt="Flow of Program 17, Data Cleaning with Comprehensions, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-17.svg" width="290"></a><br><b>17 · Data Cleaning with Comprehensions</b></td>
    <td align="center" valign="top"><a href="02-core-programming/18-reusable-tax-functions"><img alt="Flow of Program 18, Reusable Tax Functions, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-18.svg" width="290"></a><br><b>18 · Reusable Tax Functions</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="02-core-programming/19-sorting-toolkit"><img alt="Flow of Program 19, Sorting Toolkit, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-19.svg" width="290"></a><br><b>19 · Sorting Toolkit</b></td>
    <td align="center" valign="top"><a href="02-core-programming/20-scope-closures-lab"><img alt="Flow of Program 20, Scope and Closures Lab, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-20.svg" width="290"></a><br><b>20 · Scope and Closures Lab</b></td>
    <td align="center" valign="top"><a href="03-professional-python/21-unit-converter-package"><img alt="Flow of Program 21, Unit Converter Package, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-21.svg" width="290"></a><br><b>21 · Unit Converter Package</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="03-professional-python/22-expense-file-manager"><img alt="Flow of Program 22, Expense File Manager, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-22.svg" width="290"></a><br><b>22 · Expense File Manager</b></td>
    <td align="center" valign="top"><a href="03-professional-python/23-safe-calculator"><img alt="Flow of Program 23, Safe Calculator, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-23.svg" width="290"></a><br><b>23 · Safe Calculator</b></td>
    <td align="center" valign="top"><a href="03-professional-python/24-bank-account"><img alt="Flow of Program 24, Bank Account, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-24.svg" width="290"></a><br><b>24 · Bank Account</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="03-professional-python/25-employee-department"><img alt="Flow of Program 25, Employee and Department, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-25.svg" width="290"></a><br><b>25 · Employee and Department</b></td>
    <td align="center" valign="top"><a href="03-professional-python/26-vehicle-hierarchy"><img alt="Flow of Program 26, Vehicle Hierarchy, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-26.svg" width="290"></a><br><b>26 · Vehicle Hierarchy</b></td>
    <td align="center" valign="top"><a href="03-professional-python/27-payment-methods"><img alt="Flow of Program 27, Payment Methods, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-27.svg" width="290"></a><br><b>27 · Payment Methods</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="03-professional-python/28-project-setup-virtualenv"><img alt="Flow of Program 28, Project Setup with Virtual Environments, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-28.svg" width="290"></a><br><b>28 · Project Setup with Virtual Environments</b></td>
    <td align="center" valign="top"><a href="04-pythonic-python/29-lazy-number-streams"><img alt="Flow of Program 29, Lazy Number Streams, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-29.svg" width="290"></a><br><b>29 · Lazy Number Streams</b></td>
    <td align="center" valign="top"><a href="04-pythonic-python/30-timing-logging-decorators"><img alt="Flow of Program 30, Timing and Logging Decorators, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-30.svg" width="290"></a><br><b>30 · Timing and Logging Decorators</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="04-pythonic-python/31-resource-manager"><img alt="Flow of Program 31, Resource Manager, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-31.svg" width="290"></a><br><b>31 · Resource Manager</b></td>
    <td align="center" valign="top"><a href="04-pythonic-python/32-typed-product-catalogue"><img alt="Flow of Program 32, Typed Product Catalogue, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-32.svg" width="290"></a><br><b>32 · Typed Product Catalogue</b></td>
    <td align="center" valign="top"><a href="04-pythonic-python/33-word-frequency-analyzer"><img alt="Flow of Program 33, Word Frequency Analyzer, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-33.svg" width="290"></a><br><b>33 · Word Frequency Analyzer</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="04-pythonic-python/34-appointment-planner"><img alt="Flow of Program 34, Appointment Planner, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-34.svg" width="290"></a><br><b>34 · Appointment Planner</b></td>
    <td align="center" valign="top"><a href="04-pythonic-python/35-log-pattern-finder"><img alt="Flow of Program 35, Log Pattern Finder, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-35.svg" width="290"></a><br><b>35 · Log Pattern Finder</b></td>
    <td align="center" valign="top"><a href="05-real-world-python/36-customer-data-converter"><img alt="Flow of Program 36, Customer Data Converter, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-36.svg" width="290"></a><br><b>36 · Customer Data Converter</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="05-real-world-python/37-contact-database"><img alt="Flow of Program 37, Contact Database, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-37.svg" width="290"></a><br><b>37 · Contact Database</b></td>
    <td align="center" valign="top"><a href="05-real-world-python/38-weather-api-client"><img alt="Flow of Program 38, Weather API Client, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-38.svg" width="290"></a><br><b>38 · Weather API Client</b></td>
    <td align="center" valign="top"><a href="05-real-world-python/39-command-line-task-tracker"><img alt="Flow of Program 39, Command-Line Task Tracker, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-39.svg" width="290"></a><br><b>39 · Command-Line Task Tracker</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="05-real-world-python/40-shippable-package"><img alt="Flow of Program 40, Shippable Package, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-40.svg" width="290"></a><br><b>40 · Shippable Package</b></td>
    <td align="center" valign="top"><a href="06-quality/41-automated-business-logic-tests"><img alt="Flow of Program 41, Automated Business Logic Tests, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-41.svg" width="290"></a><br><b>41 · Automated Business Logic Tests</b></td>
    <td align="center" valign="top"><a href="06-quality/42-payment-service-with-test-doubles"><img alt="Flow of Program 42, Payment Service with Test Doubles, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-42.svg" width="290"></a><br><b>42 · Payment Service with Test Doubles</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="06-quality/43-typed-and-linted-project"><img alt="Flow of Program 43, Typed and Linted Project, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-43.svg" width="290"></a><br><b>43 · Typed and Linted Project</b></td>
    <td align="center" valign="top"><a href="07-concurrency/44-background-report-generator"><img alt="Flow of Program 44, Background Report Generator, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-44.svg" width="290"></a><br><b>44 · Background Report Generator</b></td>
    <td align="center" valign="top"><a href="07-concurrency/45-async-web-fetcher"><img alt="Flow of Program 45, Async Web Fetcher, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-45.svg" width="290"></a><br><b>45 · Async Web Fetcher</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="07-concurrency/46-parallel-data-processing"><img alt="Flow of Program 46, Parallel Data Processing, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-46.svg" width="290"></a><br><b>46 · Parallel Data Processing</b></td>
    <td align="center" valign="top"><a href="08-capstones/47-enterprise-banking-system"><img alt="Flow of Program 47, Enterprise Banking System, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-47.svg" width="290"></a><br><b>47 · Enterprise Banking System</b></td>
    <td align="center" valign="top"><a href="08-capstones/48-ecommerce-order-management"><img alt="Flow of Program 48, E-commerce Order Management, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-48.svg" width="290"></a><br><b>48 · E-commerce Order Management</b></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="08-capstones/49-employee-management-system"><img alt="Flow of Program 49, Employee Management System, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-49.svg" width="290"></a><br><b>49 · Employee Management System</b></td>
    <td align="center" valign="top"><a href="08-capstones/50-concurrent-order-processing-system"><img alt="Flow of Program 50, Concurrent Order Processing System, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-50.svg" width="290"></a><br><b>50 · Concurrent Order Processing System</b></td>
    <td align="center" valign="top"><a href="08-capstones/51-library-management-system"><img alt="Flow of Program 51, Library Management System, in 5 steps. The steps are listed in text below the picture." src="docs/flows/program-51.svg" width="290"></a><br><b>51 · Library Management System</b></td>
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
| 11 | [Grade Calculator](02-core-programming/11-grade-calculator) | if / elif / else, match | Ready |
| 12 | [Number Pattern Printer](02-core-programming/12-number-pattern-printer) | for / while, break / continue | Ready |
| 13 | [Student Marks Analyzer](02-core-programming/13-student-marks-analyzer) | Lists, Slicing | Ready |
| 14 | [Coordinate Planner](02-core-programming/14-coordinate-planner) | Tuples, Unpacking | Ready |
| 15 | [Unique Visitors Tracker](02-core-programming/15-unique-visitors-tracker) | Sets, Set algebra | Ready |
| 16 | [Phone Book](02-core-programming/16-phone-book) | Dictionaries, get / items | Ready |
| 17 | [Data Cleaning with Comprehensions](02-core-programming/17-data-cleaning-comprehensions) | List comprehensions, Dict and set comprehensions | Ready |
| 18 | [Reusable Tax Functions](02-core-programming/18-reusable-tax-functions) | Functions, Arguments, Return values | Ready |
| 19 | [Sorting Toolkit](02-core-programming/19-sorting-toolkit) | Lambda, sorted / key | Ready |
| 20 | [Scope and Closures Lab](02-core-programming/20-scope-closures-lab) | LEGB, global / nonlocal | Ready |

</details>

<details>
<summary><b>Phase 03 · Professional Python</b> (8 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 21 | [Unit Converter Package](03-professional-python/21-unit-converter-package) | Modules, Packages, import | Ready |
| 22 | [Expense File Manager](03-professional-python/22-expense-file-manager) | File handling, with open | Ready |
| 23 | [Safe Calculator](03-professional-python/23-safe-calculator) | try / except, Custom exceptions | Ready |
| 24 | [Bank Account](03-professional-python/24-bank-account) | Classes, Encapsulation | Ready |
| 25 | [Employee and Department](03-professional-python/25-employee-department) | Objects, Composition | Ready |
| 26 | [Vehicle Hierarchy](03-professional-python/26-vehicle-hierarchy) | Inheritance, super() | Ready |
| 27 | [Payment Methods](03-professional-python/27-payment-methods) | Polymorphism, Duck typing | Ready |
| 28 | [Project Setup with Virtual Environments](03-professional-python/28-project-setup-virtualenv) | venv, pip, requirements | Ready |

</details>

<details>
<summary><b>Phase 04 · Pythonic Python</b> (7 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 29 | [Lazy Number Streams](04-pythonic-python/29-lazy-number-streams) | Iterators, Generators | Ready |
| 30 | [Timing and Logging Decorators](04-pythonic-python/30-timing-logging-decorators) | Decorators, functools | Ready |
| 31 | [Resource Manager](04-pythonic-python/31-resource-manager) | Context managers, with | Ready |
| 32 | [Typed Product Catalogue](04-pythonic-python/32-typed-product-catalogue) | dataclasses, Type hints, Enum | Ready |
| 33 | [Word Frequency Analyzer](04-pythonic-python/33-word-frequency-analyzer) | collections, itertools | Ready |
| 34 | [Appointment Planner](04-pythonic-python/34-appointment-planner) | datetime, pathlib | Ready |
| 35 | [Log Pattern Finder](04-pythonic-python/35-log-pattern-finder) | Regular expressions | Ready |

</details>

<details>
<summary><b>Phase 05 · Real-World Python</b> (5 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 36 | [Customer Data Converter](05-real-world-python/36-customer-data-converter) | JSON, CSV | Ready |
| 37 | [Contact Database](05-real-world-python/37-contact-database) | SQLite, Transactions | Ready |
| 38 | [Weather API Client](05-real-world-python/38-weather-api-client) | HTTP, Local fake server | Ready |
| 39 | [Command-Line Task Tracker](05-real-world-python/39-command-line-task-tracker) | argparse, logging | Ready |
| 40 | [Shippable Package](05-real-world-python/40-shippable-package) | pyproject.toml, Packaging | Ready |

</details>

<details>
<summary><b>Phase 06 · Quality</b> (3 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 41 | [Automated Business Logic Tests](06-quality/41-automated-business-logic-tests) | pytest, Fixtures, parametrize | Ready |
| 42 | [Payment Service with Test Doubles](06-quality/42-payment-service-with-test-doubles) | Mocking, Dependency injection | Ready |
| 43 | [Typed and Linted Project](06-quality/43-typed-and-linted-project) | mypy, ruff | Ready |

</details>

<details>
<summary><b>Phase 07 · Concurrency</b> (3 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 44 | [Background Report Generator](07-concurrency/44-background-report-generator) | Threads, ThreadPoolExecutor | Ready |
| 45 | [Async Web Fetcher](07-concurrency/45-async-web-fetcher) | asyncio, await | Ready |
| 46 | [Parallel Data Processing](07-concurrency/46-parallel-data-processing) | multiprocessing | Ready |

</details>

<details>
<summary><b>Capstones</b> (5 programs)</summary>

| No. | Program | Concepts | Status |
|---|---|---|---|
| 47 | [Enterprise Banking System](08-capstones/47-enterprise-banking-system) | SQLite, Transactions, Tests | Ready |
| 48 | [E-commerce Order Management](08-capstones/48-ecommerce-order-management) | Dataclasses, Strategy, Tests | Ready |
| 49 | [Employee Management System](08-capstones/49-employee-management-system) | CRUD, datetime, Tests | Ready |
| 50 | [Concurrent Order Processing System](08-capstones/50-concurrent-order-processing-system) | asyncio, Thread safety | Ready |
| 51 | [Library Management System](08-capstones/51-library-management-system) | Solo build, Grading rubric | Ready |

</details>

## Inside every program

Open one program and you know where everything is in all of them:

```text
01-personal-profile-card/
├── README.md             problem, flow picture, how to run
├── run.sh                one command, no setup  (--check, --test, --solutions)
├── src/                  the program, in reading order
├── tests/                tests: unittest in Phases 1 to 5, pytest from Phase 6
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

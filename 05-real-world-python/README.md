# Phase 05 · Real-World Python

JSON, CSV, SQLite, HTTP, command-line tools and packaging. 5 programs.

| No. | Program | New ideas |
|---|---|---|
| 36 | [Customer Data Converter](36-customer-data-converter) | JSON, CSV |
| 37 | [Contact Database](37-contact-database) | SQLite, Transactions |
| 38 | [Weather API Client](38-weather-api-client) | HTTP, Local fake server |
| 39 | [Command-Line Task Tracker](39-command-line-task-tracker) | argparse, logging |
| 40 | [Shippable Package](40-shippable-package) | pyproject.toml, Packaging |

## Mastery checkpoint

Without looking at a solution, build a small command-line tool that reads a CSV file, stores the rows in SQLite, and prints a summary. Give it `argparse` options, tests that use a temporary folder, and a `pyproject.toml` that builds a wheel.

Move to Phase 6 when you can explain why you never join SQL by string, why `tomllib` and `json` need the right file mode, what a wheel contains, and why a test must not touch the real network.

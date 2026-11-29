# Phase 04 · Pythonic Python

Generators, decorators, context managers, dataclasses and regex. 7 programs.

| No. | Program | New ideas |
|---|---|---|
| 29 | [Lazy Number Streams](29-lazy-number-streams) | Iterators, Generators |
| 30 | [Timing and Logging Decorators](30-timing-logging-decorators) | Decorators, functools |
| 31 | [Resource Manager](31-resource-manager) | Context managers, with |
| 32 | [Typed Product Catalogue](32-typed-product-catalogue) | dataclasses, Type hints, Enum |
| 33 | [Word Frequency Analyzer](33-word-frequency-analyzer) | collections, itertools |
| 34 | [Appointment Planner](34-appointment-planner) | datetime, pathlib |
| 35 | [Log Pattern Finder](35-log-pattern-finder) | Regular expressions |

## Mastery checkpoint

Without looking at a solution, write a program that reads a text file lazily with a generator, groups the lines with a dictionary and `defaultdict`, filters them with a comprehension, and wraps the file handling in a small context manager of your own. Add type hints and one frozen dataclass.

Move to Phase 5 when you can explain why a generator is used up after one pass, what `with` guarantees when an error happens, what a decorator does to a function, and why `groupby` needs sorted input.

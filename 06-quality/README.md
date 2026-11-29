# Phase 06 · Quality

pytest, test doubles, type checking and linting. 3 programs.

| No. | Program | New ideas |
|---|---|---|
| 41 | [Automated Business Logic Tests](41-automated-business-logic-tests) | pytest, Fixtures, parametrize |
| 42 | [Payment Service with Test Doubles](42-payment-service-with-test-doubles) | Mocking, Dependency injection |
| 43 | [Typed and Linted Project](43-typed-and-linted-project) | mypy, ruff |

## Mastery checkpoint

Without looking at a solution, take any program from Phases 1 to 5, add full type hints so it passes `mypy --strict`, make `ruff check` clean, and write a pytest suite that uses a fixture, a parametrized test and one test double for the clock.

Move to Phase 7 when you can explain why a plain `Mock` is risky, where to patch a name, what `X | None` forces a caller to do, and why hints are not checked when the program runs.

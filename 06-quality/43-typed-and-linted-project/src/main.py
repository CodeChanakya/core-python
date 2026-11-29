"""The ledger in use, then the quality gate checking code."""
from ledger import Ledger, format_cents, load, statement
from qualitygate.checks import ROOT, run_mypy, run_ruff, summary

DATA = ROOT / "data" / "transactions.csv"


def show(title: str, lines: list[str]) -> None:
    print(title)
    for line in lines or ["(no findings)"]:
        print("   ", line)
    print()


def main() -> None:
    print("1. Loading typed transactions")
    good, problems = load(DATA.read_text(encoding="utf-8").splitlines())
    print(f"    loaded {len(good)}, refused {len(problems)}")
    for problem in problems:
        print("   ", problem)
    ledger = Ledger()
    for entry in good:
        ledger.post(entry)
    print()

    print("2. The statement")
    for line in statement(ledger).splitlines():
        print(("    " + line).rstrip())
    print()

    print("3. Questions that may have no answer return None")
    found = ledger.find("bonus")
    print("    find('bonus')  :", found)
    found = ledger.find("rent")
    print("    find('rent')   :", found.memo if found else None, "->", format_cents(found.amount) if found else "-")
    print()

    show("4. mypy --strict on the ledger package", summary(run_mypy(["src/ledger"])))
    show("5. mypy on samples/bad_types.py (path:line code)", summary(run_mypy(["samples/bad_types.py"])))
    show("6. ruff on samples/bad_style.py", summary(run_ruff(["samples/bad_style.py"])))
    show("7. ruff on the ledger package", summary(run_ruff(["src/ledger"])))

    print("8. Type hints are not checked when the program runs")
    from ledger import parse_amount
    try:
        print("    parse_amount(12) ->", parse_amount(12))             # type: ignore[arg-type]
    except AttributeError as error:
        print("    parse_amount(12) fails only because of what the function does with it:", type(error).__name__)
    print("    mypy would have refused that line before the program ever started")


if __name__ == "__main__":
    main()

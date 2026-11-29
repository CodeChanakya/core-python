"""Runs thirteen lines of input through the calculator, good and bad."""
import calc

LINES = [
    "12 + 7",
    "10 / 4",
    "10 // 4",
    "2 ** 10",
    "7 % 3",
    "8 / 0",
    "abc + 1",
    "5 ^ 2",
    "3 +",
    "sqrt 144",
    "sqrt -4",
    "2 ** 100000000",
    "10.0 ** 400",
]


def main():
    for line in LINES:
        print(f"{line:<16}-> {calc.run_line(line)}")
    print()

    print("The order of events:")
    for function, args in ((calc.evaluate, ("1 + 1",)), (calc.evaluate, ("1 / 0",))):
        log = []
        outcome = calc.attempt(function, *args, log=log)
        print(f"  {args[0]:<8} {' > '.join(log):<28} {outcome}")
    print()

    print("The family of errors:")
    for cls in (calc.ParseError, calc.MathDomainError):
        print("  ", " -> ".join(parent.__name__ for parent in cls.__mro__[:-1]))
    print("   ParseError is a CalcError:", issubclass(calc.ParseError, calc.CalcError))
    print()

    print("safe_divide(9, 3):", calc.safe_divide(9, 3))
    print("safe_divide(9, 0):", calc.safe_divide(9, 0), "| with a default:", calc.safe_divide(9, 0, default=0))
    print("first_number(['x', '', '4.5', '9']):", calc.first_number(["x", "", "4.5", "9"]))
    print()

    try:
        calc.apply("/", 1, 0)
    except calc.MathDomainError as error:
        print("The error:", error)
        print("Its cause :", type(error.__cause__).__name__, "-", error.__cause__)


if __name__ == "__main__":
    main()

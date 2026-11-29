"""Casting traps, and four form rows cleaned."""
from form_cleaner import clean_row


def traps():
    print("Casting in action:")
    print(f"  int('42') + 1          = {int('42') + 1}")
    print(f"  int(' 42 ')            = {int(' 42 ')}      (spaces are fine)")
    print(f"  float('3.5') + 1       = {float('3.5') + 1}")
    print(f"  str(42) + '!'          = {str(42) + '!'}")
    print(f"  int(3.99)              = {int(3.99)}        (cuts, does not round)")
    print(f"  round(3.99)            = {round(3.99)}")
    print(f"  round(2.5), round(3.5) = {round(2.5)}, {round(3.5)}   (halves go to the even one)")
    print(f"  int(True), float(7)    = {int(True)}, {float(7)}")
    print(f"  list('abc')            = {list('abc')}")

    print()
    print("Truthiness: what bool() says")
    for value in (0, 1, -1, "", "no", "False", None, [], [0], 0.0):
        print(f"  bool({value!r:<8}) = {bool(value)}")

    print()
    print("Things that cannot be converted:")
    for text in ("3.5", "", "ten", "1,000"):
        try:
            int(text)
        except ValueError as error:
            print(f"  int({text!r:<6}) -> ValueError: {error}")


def main():
    traps()

    rows = [
        {"name": "Asha Verma", "age": "29", "salary": "52000.50", "newsletter": "yes"},
        {"name": "  Bilal  ", "age": " 41 ", "salary": "0", "newsletter": "No"},
        {"name": "", "age": "twenty", "salary": "-5", "newsletter": "maybe"},
        {"name": "Chitra", "age": "3.5", "salary": "1e3", "newsletter": "FALSE"},
    ]
    print()
    print("Form rows:")
    for number, row in enumerate(rows, 1):
        values, problems = clean_row(row)
        print(f"  Row {number}: {'OK' if not problems else str(len(problems)) + ' problem(s)'}")
        for key, value in values.items():
            print(f"    {key:<10} {value!r}")
        for problem in problems:
            print(f"    ! {problem}")


if __name__ == "__main__":
    main()

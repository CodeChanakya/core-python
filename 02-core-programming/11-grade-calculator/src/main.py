"""A report card for six students, then a tour of match."""
from grade import letter_grade, result_text

STUDENTS = [
    ("Asha", 92, 88),
    ("Bilal", 75, 80),
    ("Chitra", 59, 95),
    ("Dev", 40, 75),
    ("Esha", 39, 90),
    ("Farid", 88, 60),
]


def describe(value):
    """match can look at the shape of a value, not only at its contents."""
    match value:
        case 0:
            return "zero"
        case int() | float() if value < 0:
            return "negative number"
        case int():
            return "whole number"
        case float():
            return "decimal number"
        case "" | None:
            return "nothing"
        case str():
            return "text"
        case [first, *_]:
            return f"a list starting with {first!r}"
        case []:
            return "an empty list"
        case _:
            return "something else"


def main():
    print(f"{'Name':<8}{'Marks':>6}{'Attend.':>9}  Result")
    for name, marks, attendance in STUDENTS:
        print(f"{name:<8}{marks:>6}{attendance:>8}%  {result_text(marks, attendance)}")

    print()
    print("The edges of each band:")
    for marks in (100, 90, 89, 75, 74, 60, 59, 40, 39, 0):
        print(f"  {marks:>3} -> {letter_grade(marks)}")

    print()
    print("match, looking at the shape of a value:")
    for value in (0, -3, 7, 2.5, "", "hi", [4, 5], [], (1, 2)):
        print(f"  {value!r:<10} -> {describe(value)}")


if __name__ == "__main__":
    main()

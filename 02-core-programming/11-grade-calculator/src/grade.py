"""Turns marks into grades and decides who has passed."""

PASS_MARKS = 40
MIN_ATTENDANCE = 75  # percent


def check_marks(marks):
    """Refuse marks that cannot be real: below 0 or above 100."""
    if not 0 <= marks <= 100:        # a chained comparison, as in Program 7
        raise ValueError(f"marks must be between 0 and 100, not {marks}")


def letter_grade(marks):
    """A, B, C, D or F. The checks run from the top, and the first true one wins."""
    check_marks(marks)
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= PASS_MARKS:
        return "D"
    else:
        return "F"


def grade_point(letter):
    """The grade point for a letter. `match` compares one value with several patterns."""
    match letter:
        case "A":
            return 10
        case "B":
            return 8
        case "C":
            return 6
        case "D":
            return 4
        case "F":
            return 0
        case _:                       # the underscore matches anything that is left
            raise ValueError(f"unknown grade: {letter!r}")


def has_passed(marks, attendance):
    """Passing needs both enough marks and enough attendance."""
    check_marks(marks)
    return marks >= PASS_MARKS and attendance >= MIN_ATTENDANCE


def result_text(marks, attendance):
    """One line for a report card, such as 'B (8) - Pass'."""
    letter = letter_grade(marks)
    verdict = "Pass" if has_passed(marks, attendance) else "Fail"   # a conditional expression
    if marks >= PASS_MARKS and attendance < MIN_ATTENDANCE:
        verdict += " (attendance too low)"
    return f"{letter} ({grade_point(letter)}) - {verdict}"

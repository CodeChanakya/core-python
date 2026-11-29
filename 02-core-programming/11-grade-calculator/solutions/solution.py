"""Worked answers to exercises 2, 4 and 6."""
from grade import letter_grade


def is_leap_year(year):
    """Exercise 2: with if / elif / else, not one expression."""
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


def plus_minus_grade(marks):
    """Exercise 4: add a + or - to B, C and D (top three of each band get +, bottom three get -)."""
    letter = letter_grade(marks)
    if letter in ("A", "F"):
        return letter
    low = {"B": 75, "C": 60, "D": 40}[letter]
    high = {"B": 89, "C": 74, "D": 59}[letter]
    if marks >= high - 2:
        return letter + "+"
    if marks <= low + 2:
        return letter + "-"
    return letter


def fizzbuzz_word(number):
    """Exercise 6: 'Fizz' for multiples of 3, 'Buzz' for 5, 'FizzBuzz' for both, else the number as text."""
    match (number % 3 == 0, number % 5 == 0):
        case (True, True):
            return "FizzBuzz"
        case (True, False):
            return "Fizz"
        case (False, True):
            return "Buzz"
        case _:
            return str(number)

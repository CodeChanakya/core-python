"""Loops: patterns, tables and small number puzzles. Every function returns data; main.py prints it."""


def triangle(rows):
    """A right triangle of stars. Row 1 has one star, row 2 has two, and so on."""
    lines = []
    for row in range(1, rows + 1):       # range(1, 4) gives 1, 2, 3: the end is not included
        lines.append("*" * row)
    return lines


def pyramid(rows):
    """A centred pyramid. Each row has spaces on the left, then an odd number of stars."""
    lines = []
    for row in range(1, rows + 1):
        spaces = " " * (rows - row)
        stars = "*" * (2 * row - 1)
        lines.append(spaces + stars)
    return lines


def number_staircase(rows):
    """1 / 12 / 123 ... a nested loop builds each row one digit at a time."""
    lines = []
    for row in range(1, rows + 1):
        text = ""
        for digit in range(1, row + 1):
            text += str(digit)
        lines.append(text)
    return lines


def multiplication_table(number, up_to=10):
    """Lines such as '7 x 3 = 21'."""
    return [f"{number} x {k} = {number * k}" for k in range(1, up_to + 1)]


def fizzbuzz(limit):
    """Words for 1..limit: multiples of 3 say Fizz, of 5 say Buzz, of both say FizzBuzz."""
    words = []
    for n in range(1, limit + 1):
        if n % 15 == 0:
            words.append("FizzBuzz")
        elif n % 3 == 0:
            words.append("Fizz")
        elif n % 5 == 0:
            words.append("Buzz")
        else:
            words.append(str(n))
    return words


def digit_sum(number):
    """Add the digits of a whole number with a while loop: 1234 -> 10."""
    number = abs(number)
    total = 0
    while number > 0:                    # runs until nothing is left
        total += number % 10             # the last digit
        number //= 10                    # drop the last digit
    return total


def collatz_steps(start):
    """The Collatz chain: halve when even, otherwise 3n + 1, until 1. Returns the whole chain."""
    if start < 1:
        raise ValueError("start must be 1 or more")
    chain = [start]
    while chain[-1] != 1:
        n = chain[-1]
        chain.append(n // 2 if n % 2 == 0 else 3 * n + 1)
    return chain


def first_multiple_above(step, floor):
    """The first multiple of `step` that is greater than `floor`. Uses break to stop early."""
    n = step
    while True:                          # an endless loop that break ends from the inside
        if n > floor:
            break
        n += step
    return n


def odd_numbers(limit):
    """1..limit without the even ones, using continue to skip them."""
    found = []
    for n in range(1, limit + 1):
        if n % 2 == 0:
            continue                     # go straight to the next n
        found.append(n)
    return found


def primes_up_to(limit):
    """All primes up to limit. The for-else runs `else` only when the loop was not broken."""
    primes = []
    for candidate in range(2, limit + 1):
        for divisor in range(2, candidate):
            if candidate % divisor == 0:
                break                    # found a divisor: not a prime
        else:
            primes.append(candidate)     # no break happened: a prime
    return primes

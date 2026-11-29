"""Prints every pattern, each under a heading."""
import patterns


def show(title, lines):
    print(f"--- {title}")
    for line in lines:
        print(line)
    print()


def main():
    show("Triangle, 4 rows", patterns.triangle(4))
    show("Pyramid, 4 rows", patterns.pyramid(4))
    show("Number staircase, 5 rows", patterns.number_staircase(5))
    show("Table of 7, first five lines", patterns.multiplication_table(7, 5))
    show("FizzBuzz to 15", [" ".join(patterns.fizzbuzz(15))])
    show("Digit sums", [f"{n} -> {patterns.digit_sum(n)}" for n in (7, 1234, 999, 0)])
    chain = patterns.collatz_steps(6)
    show("Collatz from 6", [" -> ".join(map(str, chain)), f"{len(chain) - 1} steps"])
    show("First multiple of 7 above 50", [str(patterns.first_multiple_above(7, 50))])
    show("Odd numbers to 10", [str(patterns.odd_numbers(10))])
    show("Primes to 30", [str(patterns.primes_up_to(30))])


if __name__ == "__main__":
    main()

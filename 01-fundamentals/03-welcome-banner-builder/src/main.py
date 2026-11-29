"""Prints a welcome banner, three greetings and a countdown."""
from banner import countdown_line, greet, make_banner


def main():
    print(make_banner("Welcome to Core Python"))
    print()
    for language in ("english", "hindi", "spanish", "klingon"):
        print(greet("Priya", language))
    print()
    # print() joins several values with `sep` and ends with `end`.
    print("Starting in", 3, 2, 1, sep=" ... ", end=" ... ")
    print("Go!")
    print(countdown_line(5))


# This line means: run main() when the file is started directly,
# but not when another file imports it. Every later program uses it.
if __name__ == "__main__":
    main()

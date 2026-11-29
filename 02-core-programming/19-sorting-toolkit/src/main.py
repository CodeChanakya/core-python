"""A register of six students sorted six different ways."""
import toolkit

REGISTER = [
    {"name": "Asha", "marks": 92, "age": 20},
    {"name": "bilal", "marks": 75, "age": 22},
    {"name": "Chitra", "marks": 92, "age": 19},
    {"name": "Dev", "marks": 40, "age": 21},
    {"name": "esha", "marks": 75, "age": 20},
    {"name": "Farid", "marks": 88, "age": 23},
]


def names(records):
    return [record["name"] for record in records]


def main():
    print("As entered:        ", names(REGISTER))
    print("By name (default): ", names(toolkit.sort_by(REGISTER, "name")))
    print("By name, no case:  ", sorted((r["name"] for r in REGISTER), key=str.lower))
    print("By age:            ", names(toolkit.sort_by(REGISTER, "age")))
    print("By marks, high first:", names(toolkit.sort_by(REGISTER, "marks", reverse=True)))
    print("Marks, then name:  ", names(toolkit.best_first_then_name(REGISTER)))
    print("Original unchanged:", names(REGISTER) == ["Asha", "bilal", "Chitra", "Dev", "esha", "Farid"])
    print()

    print("Sort with itemgetter:", names(toolkit.sort_by_field_fast(REGISTER, "age")))
    top = toolkit.top_n(REGISTER, 3, key=lambda r: r["marks"])
    print("Top three by marks:", [(r["name"], r["marks"]) for r in top])
    print()

    words = ["pear", "Apple", "fig", "banana", "Cherry", "kiwi"]
    print("Plain sort:        ", sorted(words))
    print("Ignoring case:     ", toolkit.sort_words(words))
    print("Length, then alpha:", toolkit.sort_by_length_then_alpha(words))
    print()

    print("A lambda is a function with no name:", (lambda x: x + 1)(41))
    print("Apply three functions to 'Python':",
          toolkit.apply_all([len, str.upper, lambda s: s[::-1]], "Python"))
    shout = toolkit.compose(str.strip, str.upper)
    print("compose(strip, upper)('  hi  '):", repr(shout("  hi  ")))
    print("Squares of evens in 1..10:", toolkit.squares_of_evens(range(1, 11)))
    print("Product of 1..5:", toolkit.product(range(1, 6)))
    print()

    data = [5, 2, 9, 1, 7, 3]
    print("bubble_sort", data, "->", toolkit.bubble_sort(data))
    print("with a key (descending by negating):", toolkit.bubble_sort(data, key=lambda n: -n))


if __name__ == "__main__":
    main()

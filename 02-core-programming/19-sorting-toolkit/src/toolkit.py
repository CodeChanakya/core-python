"""Sorting, and passing functions around."""
from functools import reduce
from operator import itemgetter


def sort_by(records, field, reverse=False):
    """Sort a list of dicts by one field. Returns a new list."""
    return sorted(records, key=lambda record: record[field], reverse=reverse)


def sort_by_field_fast(records, field):
    """The same as sort_by, using itemgetter instead of a lambda."""
    return sorted(records, key=itemgetter(field))


def best_first_then_name(records):
    """Highest marks first; students with equal marks in alphabetical order.
    The minus sign flips the marks so one ascending sort does both jobs."""
    return sorted(records, key=lambda r: (-r["marks"], r["name"]))


def sort_words(words):
    """Alphabetical order that ignores capitals, so 'apple' comes before 'Banana'."""
    return sorted(words, key=str.lower)           # a method used as the key function


def sort_by_length_then_alpha(words):
    """Shortest first; words of equal length alphabetically."""
    return sorted(words, key=lambda w: (len(w), w))


def top_n(items, n, key):
    """The n largest items by `key`."""
    return sorted(items, key=key, reverse=True)[:n]


def apply_all(functions, value):
    """Call each function on the same value. Functions are values like any other."""
    return [function(value) for function in functions]


def compose(first, second):
    """A new function that runs `first` and then `second` on its result."""
    return lambda value: second(first(value))


def squares_of_evens(numbers):
    """map and filter with lambda. A comprehension (Program 17) does the same."""
    evens = filter(lambda n: n % 2 == 0, numbers)
    return list(map(lambda n: n * n, evens))


def product(numbers):
    """Multiply all the numbers together. reduce folds a list into one value."""
    return reduce(lambda total, n: total * n, numbers, 1)


def bubble_sort(items, key=None):
    """Sort by repeatedly swapping neighbours that are in the wrong order. Returns a new list.
    Fine for learning, slow for big lists. sorted() is far faster and does the same job."""
    if key is None:
        key = lambda value: value                  # by default compare the items themselves
    result = list(items)                           # copy, so the input is not changed
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if key(result[i]) > key(result[i + 1]):
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:                            # a clean pass means the list is sorted
            break
    return result

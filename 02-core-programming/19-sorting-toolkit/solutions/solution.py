"""Worked answers to exercises 1, 3 and 5."""


def sort_by_last_letter(words):
    """Exercise 1: order words by their last letter."""
    return sorted(words, key=lambda word: word[-1])


def sort_by_two_fields(records, first, second):
    """Exercise 3: sort by `first`, then `second`, both ascending."""
    return sorted(records, key=lambda record: (record[first], record[second]))


def selection_sort(items):
    """Exercise 5: find the smallest of the rest and move it to the front, one position at a time."""
    result = list(items)
    for start in range(len(result)):
        smallest = start
        for i in range(start + 1, len(result)):
            if result[i] < result[smallest]:
                smallest = i
        result[start], result[smallest] = result[smallest], result[start]
    return result

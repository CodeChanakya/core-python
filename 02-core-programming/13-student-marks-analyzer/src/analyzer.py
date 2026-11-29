"""Working with a list of marks."""


def total(marks):
    """Add the marks with a loop (the built-in sum does the same)."""
    result = 0
    for mark in marks:
        result += mark
    return result


def average(marks):
    """The mean. An empty list has no average, so say so instead of dividing by zero."""
    if not marks:                          # an empty list is falsy
        raise ValueError("no marks to average")
    return sum(marks) / len(marks)


def median(marks):
    """The middle value of the sorted marks; the mean of the two middle ones for an even count."""
    if not marks:
        raise ValueError("no marks")
    ordered = sorted(marks)                # sorted() returns a NEW list; marks is untouched
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def best_and_worst(names, marks):
    """Return ((name, mark) of the highest, (name, mark) of the lowest)."""
    high = marks.index(max(marks))         # index() finds the first position of a value
    low = marks.index(min(marks))
    return (names[high], marks[high]), (names[low], marks[low])


def top(marks, count):
    """The `count` highest marks, highest first."""
    return sorted(marks, reverse=True)[:count]      # a slice: the first `count` items


def ranking(names, marks):
    """Names with marks, best first. Equal marks keep their original order (the sort is stable)."""
    pairs = list(zip(names, marks))
    pairs.sort(key=lambda pair: pair[1], reverse=True)   # sort() changes this list in place
    return pairs


def above_average(names, marks):
    """Names of students strictly above the class average."""
    mean = average(marks)
    result = []
    for name, mark in zip(names, marks):
        if mark > mean:
            result.append(name)
    return result


def with_curve(marks, bonus, cap=100):
    """A new list with `bonus` added to each mark, never above `cap`. The original is not changed."""
    curved = []
    for mark in marks:
        curved.append(min(mark + bonus, cap))
    return curved


def grade_counts(marks):
    """How many marks fall in each band, as a list of four counts: 90+, 75-89, 40-74, below 40."""
    counts = [0, 0, 0, 0]
    for mark in marks:
        if mark >= 90:
            counts[0] += 1
        elif mark >= 75:
            counts[1] += 1
        elif mark >= 40:
            counts[2] += 1
        else:
            counts[3] += 1
    return counts


def add_late_mark(marks, name_list, name, mark):
    """Changes both lists in place: the student goes on the end."""
    name_list.append(name)
    marks.append(mark)


def drop_student(names, marks, name):
    """Remove a student from both lists, in place. Returns the mark that was removed."""
    position = names.index(name)           # raises ValueError if the name is not there
    names.pop(position)                    # pop(i) removes and returns the item at i
    return marks.pop(position)


def last_three(marks):
    """The last three marks, using a negative slice."""
    return marks[-3:]

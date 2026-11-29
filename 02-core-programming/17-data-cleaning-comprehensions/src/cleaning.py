"""Cleaning messy sign-up data with comprehensions."""


def clean_names(raw_names):
    """Strip spaces, fix the capitals and drop blanks.
    The loop version of this function would take five lines."""
    return [name.strip().title() for name in raw_names if name.strip()]


def to_ints(texts):
    """Keep only the texts that are whole numbers, and convert them."""
    return [int(text) for text in texts if text.strip().isdigit()]


def adults(ages, limit=18):
    """Ages at or above the limit."""
    return [age for age in ages if age >= limit]


def age_labels(ages, limit=18):
    """A word for each age. The condition in the VALUE uses if/else, so there is no filter."""
    return ["adult" if age >= limit else "minor" for age in ages]


def unique_emails(raw_emails):
    """A set comprehension: lower-case, trimmed and with no repeats."""
    return {email.strip().lower() for email in raw_emails if "@" in email}


def name_to_length(names):
    """A dict comprehension: {name: number of letters}."""
    return {name: len(name) for name in names}


def squares(numbers):
    """Each number squared."""
    return [n * n for n in numbers]


def flatten(rows):
    """[[1, 2], [3]] -> [1, 2, 3]. Two for clauses, read left to right like two nested loops."""
    return [item for row in rows for item in row]


def transpose(matrix):
    """Rows become columns. A comprehension inside a comprehension."""
    if not matrix:
        return []
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]


def total_age(ages):
    """A generator expression: no list is built, the numbers are summed as they are produced."""
    return sum(age for age in ages)


def any_minor(ages, limit=18):
    """True if at least one age is below the limit. any() stops at the first True."""
    return any(age < limit for age in ages)


def initials(names):
    """'asha rao' -> 'AR'. A comprehension inside a comprehension keeps this to one expression."""
    return ["".join(word[0] for word in name.split()).upper() for name in names]


def loop_version_of_clean_names(raw_names):
    """The same as clean_names, written as a loop, to compare."""
    result = []
    for name in raw_names:
        if name.strip():
            result.append(name.strip().title())
    return result

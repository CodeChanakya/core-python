"""Worked answers to exercises 2, 4 and 6."""
import keyword

from syntax_check import check_source


def is_valid(source):
    """Exercise 2: True when the source has no syntax error."""
    return check_source(source) == "ok"


def reserved_words_in(text):
    """Exercise 4: the reserved words that appear in `text`, in the order they first appear."""
    found = []
    for word in text.replace("(", " ").replace(")", " ").replace(":", " ").split():
        if keyword.iskeyword(word) and word not in found:
            found.append(word)
    return found


def first_error_line(source):
    """Exercise 6: the line number of the first error, or None when the source is valid."""
    result = check_source(source)
    if result == "ok":
        return None
    return int(result.rsplit(" ", 1)[1])

"""Worked answers to exercises 2, 3 and 5."""
from banner import GREETINGS


def greet_many(names, language="english"):
    """Exercise 2: one greeting per name, joined by newlines."""
    word = GREETINGS.get(language.lower(), GREETINGS["english"])
    return "\n".join(f"{word}, {name}!" for name in names)


def boxed(text, border="*"):
    """Exercise 3: a banner with a border on all four sides."""
    middle = f"{border} {text} {border}"
    edge = border * len(middle)
    return "\n".join([edge, middle, edge])


def shout(text):
    """Exercise 5: the text in capitals with an exclamation mark, unless it already ends with one."""
    text = text.upper()
    return text if text.endswith("!") else text + "!"

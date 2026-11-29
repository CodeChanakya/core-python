"""Builds welcome banners and greetings."""

GREETINGS = {
    "english": "Hello",
    "hindi": "Namaste",
    "spanish": "Hola",
}


def make_banner(text, width=40, border="*"):
    """Return `text` centred between two lines of border characters.

    The banner is always at least four characters wider than the text,
    so a long message never gets cut off.
    """
    width = max(width, len(text) + 4)
    line = border * width
    middle = text.center(width)
    return "\n".join([line, middle, line])


def greet(name, language="english"):
    """Return a greeting such as 'Hello, Priya!'.

    An unknown language falls back to English instead of failing.
    """
    word = GREETINGS.get(language.lower(), GREETINGS["english"])
    return f"{word}, {name}!"


def countdown_line(start):
    """Return '3 2 1 Go!' for a start of 3, built the way print() would write it."""
    numbers = range(start, 0, -1)
    return " ".join(str(number) for number in numbers) + " Go!"

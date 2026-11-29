"""Builds a short personal profile card as text.

This is the first program in the course, so it stays small on purpose:
take a few facts, lay them out as labelled lines between two borders.
"""

WIDTH = 30  # how many characters wide the card is


def build_card(name, age, city, role, learning):
    """Return the profile card as one string, ready to print.

    The facts can be any kind of value. Each one is turned into text when
    the line is built, so an age of 29 and an age of "29" give the same card.
    """
    border = "=" * WIDTH
    lines = [
        border,
        "  PERSONAL PROFILE",
        border,
        f"Name     : {name}",
        f"Age      : {age}",
        f"City     : {city}",
        f"Role     : {role}",
        f"Learning : {learning}",
        border,
    ]
    return "\n".join(lines)

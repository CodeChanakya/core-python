"""Worked answers to exercises 2, 4 and 6."""
from profile_card import WIDTH, build_card


def build_card_with_hobby(name, age, city, role, learning, hobby):
    """Exercise 2: the same card with one more fact, the hobby."""
    lines = build_card(name, age, city, role, learning).split("\n")
    lines.insert(-1, f"Hobby    : {hobby}")
    return "\n".join(lines)


def age_in_months(age):
    """Exercise 4: a whole number of years as months."""
    return age * 12


def build_aligned_card(facts):
    """Exercise 6: a card for any labels, with every colon in one column.

    `facts` is a list of (label, value) pairs.
    """
    label_width = max(len(label) for label, _ in facts)
    border = "=" * WIDTH
    lines = [border]
    for label, value in facts:
        lines.append(f"{label.ljust(label_width)} : {value}")
    lines.append(border)
    return "\n".join(lines)

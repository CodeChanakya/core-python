"""Prints a personal profile card.

Run it with:  python3 src/main.py
"""
from profile_card import build_card

# Each line gives a value a name. Python works out the kind of value
# (text, whole number) by itself, so there is nothing to declare.
name = "Priya Nair"
age = 29
city = "Pune"
role = "QA engineer"
learning = "Python"

print(build_card(name, age, city, role, learning))

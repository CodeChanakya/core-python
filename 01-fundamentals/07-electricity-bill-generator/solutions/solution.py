"""Worked answers to exercises 2, 4 and 6."""
from bill import SLABS, energy_charge


def is_leap_year(year):
    """Exercise 2: divisible by 4, except centuries, unless divisible by 400. One expression."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def average_price(units):
    """Exercise 4: the average paise paid per unit, rounded down. Zero units: 0."""
    return energy_charge(units) // units if units > 0 else 0


def units_for_budget(budget_paise):
    """Exercise 6: the most whole units that the energy charge allows within a budget."""
    units = 0
    while energy_charge(units + 1) <= budget_paise:
        units += 1
    return units


def clamp(value, low, high):
    """Extra: keep a value between low and high with min and max, the same trick the slabs use."""
    return min(max(value, low), high)

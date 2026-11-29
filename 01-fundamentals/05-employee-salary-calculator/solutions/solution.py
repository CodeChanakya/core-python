"""Worked answers to exercises 2, 4 and 6."""
from salary import gross_pay, net_pay


def annual_net(basic, bonus=0):
    """Exercise 2: twelve months of net pay."""
    return net_pay(basic, bonus) * 12


def swap(first, second):
    """Exercise 4: return the two values the other way round, with no helper variable."""
    first, second = second, first
    return first, second


def raise_basic(basic, percent):
    """Exercise 6: basic pay after a raise of `percent` per cent, rounded down to a whole rupee."""
    basic += basic * percent // 100
    return basic


def take_home_share(basic, bonus=0):
    """Exercise 6 (extra): the whole-number percentage of gross pay that reaches the bank."""
    return net_pay(basic, bonus) * 100 // gross_pay(basic, bonus)

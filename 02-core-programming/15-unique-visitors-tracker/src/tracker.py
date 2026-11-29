"""Visitors as sets: one copy of each name, no order, very fast to search."""


def unique(visits):
    """Remove repeats from a list of visits. The order is lost: sets have none."""
    return set(visits)


def returning(first_day, later_day):
    """People who came on both days: the intersection."""
    return first_day & later_day


def new_visitors(today, before):
    """People here today who were not here before: the difference."""
    return today - before


def lost_visitors(before, today):
    """People who were here before and are not here today."""
    return before - today


def ever_seen(*days):
    """Everyone who came on any of the days: the union."""
    seen = set()
    for day in days:
        seen |= day                        # |= adds every item of `day` into `seen`
    return seen


def came_every_day(*days):
    """People who came on every day. With no days there is nobody to name, so the answer is empty."""
    if not days:
        return set()
    result = set(days[0])                  # copy, so the first day is not changed
    for day in days[1:]:
        result &= day
    return result


def came_on_one_side_only(a, b):
    """In a or in b, but not in both: the symmetric difference."""
    return a ^ b


def came_exactly_once(*days):
    """People who appear on exactly one of the days."""
    counts = {}
    for day in days:
        for person in day:
            counts[person] = counts.get(person, 0) + 1
    return {person for person, seen in counts.items() if seen == 1}   # a set comprehension


def is_regular(person, *days):
    """True if the person came on every day."""
    return all(person in day for day in days)


def all_of_group_came(group, day):
    """True if everyone in `group` is in `day`: a subset test."""
    return group <= day

"""Worked answers to exercises 2, 3 and 5. They use projectsetup from ../src."""
from projectsetup import parse_text, to_text, version_tuple


def newest(versions):
    """Exercise 2: the highest version text of a list, compared as numbers. None for an empty list."""
    if not versions:
        return None
    return max(versions, key=version_tuple)


def pin_all(requirements, installed):
    """Exercise 3: requirements text with every package pinned to the installed version.
    Packages that are not installed are left as they were."""
    found, _ = parse_text(requirements)
    pinned = []
    for r in found:
        if r.name in installed:
            r = r._replace(operator="==", version=installed[r.name])
        pinned.append(r)
    return to_text(pinned)


def merge_requirements(first, second):
    """Exercise 5: combine two requirements texts. If a package is in both, the second wins. Result is sorted."""
    merged = {}
    for text in (first, second):
        for r in parse_text(text)[0]:
            merged[r.name] = r
    return to_text(list(merged.values()))

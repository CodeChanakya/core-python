"""Checks that this Python installation is ready for the course."""
import importlib.util
import sys
from collections import namedtuple

MINIMUM = (3, 12)  # the oldest Python the course supports

# A tiny record with three named fields. Programs 24 to 27 build real classes;
# a namedtuple is the lightest way to carry a few values together.
Check = namedtuple("Check", ["name", "ok", "advice"])


def check_version(version_info=sys.version_info, minimum=MINIMUM):
    """Is this Python at least the minimum version?

    `version_info` is compared with the minimum as a pair of numbers, so
    (3, 13) is bigger than (3, 12) and (3, 9) is smaller. Comparing the
    text "3.9" with "3.12" would go wrong, because "9" sorts after "1".
    """
    wanted = f"Python {minimum[0]}.{minimum[1]} or newer"
    if tuple(version_info[:2]) >= minimum:
        return Check(wanted, True, "")
    found = f"{version_info[0]}.{version_info[1]}"
    return Check(wanted, False, f"You have {found}. Install a newer Python from python.org.")


def check_module(name, advice, find_spec=importlib.util.find_spec):
    """Can the module called `name` be imported?

    `find_spec` looks for a module without running it, so the check is safe
    and fast. It is a parameter so a test can pretend a module is missing.
    """
    found = find_spec(name) is not None
    return Check(f"The {name} module is available", found, "" if found else advice)


def run_checks(version_info=sys.version_info, find_spec=importlib.util.find_spec):
    """Run every check and return them as a list."""
    return [
        check_version(version_info),
        check_module("pip", "Install pip: python3 -m ensurepip --upgrade", find_spec),
        check_module("venv", "Install the venv package for your system, for example: sudo apt install python3-venv", find_spec),
    ]


def format_report(checks):
    """Turn the checks into the lines the program prints."""
    lines = []
    for check in checks:
        mark = "ok  " if check.ok else "FAIL"
        lines.append(f"[{mark}] {check.name}")
        if not check.ok:
            lines.append(f"       -> {check.advice}")
    passed = sum(1 for check in checks if check.ok)
    if passed == len(checks):
        lines.append(f"All {len(checks)} checks passed. Python is ready.")
    else:
        lines.append(f"{passed} of {len(checks)} checks passed. Fix the lines marked FAIL.")
    return lines

"""Reading requirements.txt lines and checking versions."""
import re
from collections import namedtuple

Requirement = namedtuple("Requirement", ["name", "operator", "version"])

OPERATORS = ("==", "!=", ">=", "<=", "~=", ">", "<")      # two-character operators are listed first
LINE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)\s*(==|!=|>=|<=|~=|>|<)?\s*([0-9][0-9A-Za-z.]*)?$")


def normalise_name(name):
    """Package names ignore case and treat '-', '_' and '.' alike: 'Flask_SQLAlchemy' == 'flask-sqlalchemy'."""
    return re.sub(r"[-_.]+", "-", name).lower()


def version_tuple(text):
    """'1.10.2' -> (1, 10, 2). Numbers compare as numbers; the text '1.10' < '1.9' would be wrong."""
    parts = []
    for piece in text.split("."):
        if not piece.isdigit():
            raise ValueError(f"not a plain version number: {text!r}")
        parts.append(int(piece))
    return tuple(parts)


def parse_line(line):
    """One line of requirements.txt. Returns a Requirement, or None for a blank line or a comment."""
    line = line.split("#", 1)[0].strip()                   # drop comments, including ones after a requirement
    if not line:
        return None
    match = LINE.match(line)
    if not match:
        raise ValueError(f"cannot understand {line!r}")
    name, operator, version = match.groups()
    if (operator is None) != (version is None):
        raise ValueError(f"{line!r} needs both an operator and a version")
    return Requirement(normalise_name(name), operator, version)


def parse_text(text):
    """Parse a whole file. Returns (requirements, problems); a bad line is reported, not fatal."""
    found, problems, seen = [], [], set()
    for number, line in enumerate(text.splitlines(), start=1):
        try:
            requirement = parse_line(line)
        except ValueError as error:
            problems.append(f"line {number}: {error}")
            continue
        if requirement is None:
            continue
        if requirement.name in seen:
            problems.append(f"line {number}: {requirement.name} is listed twice")
            continue
        seen.add(requirement.name)
        found.append(requirement)
    return found, problems


def unpinned(requirements):
    """Names that are not pinned to an exact version with '=='. These can change under you."""
    return sorted(r.name for r in requirements if r.operator != "==")


def to_text(requirements):
    """Back to file text, sorted by name so that the file is the same every time."""
    lines = []
    for r in sorted(requirements, key=lambda r: r.name):
        lines.append(r.name if r.operator is None else f"{r.name}{r.operator}{r.version}")
    return "\n".join(lines) + ("\n" if lines else "")


def satisfies(requirement, installed):
    """Does the installed version text meet the requirement?"""
    if requirement.operator is None:
        return True
    have, want = version_tuple(installed), version_tuple(requirement.version)
    size = max(len(have), len(want))
    have += (0,) * (size - len(have))                       # 1.2 and 1.2.0 are the same version
    padded = want + (0,) * (size - len(want))
    operator = requirement.operator
    if operator == "==":
        return have == padded
    if operator == "!=":
        return have != padded
    if operator == ">=":
        return have >= padded
    if operator == "<=":
        return have <= padded
    if operator == ">":
        return have > padded
    if operator == "<":
        return have < padded
    # "~=" means "compatible with": at least this version, but the same series (~=1.4.2 -> >=1.4.2 and <1.5)
    if len(want) < 2:
        raise ValueError("~= needs a version with at least two parts")
    series = want[:-1]
    return have >= padded and have[:len(series)] == series


def check_installed(requirements, installed):
    """Compare requirements with {name: version}. Returns (missing, wrong), each a sorted list of text."""
    missing, wrong = [], []
    for r in requirements:
        if r.name not in installed:
            missing.append(r.name)
        elif not satisfies(r, installed[r.name]):
            wrong.append(f"{r.name} {installed[r.name]} does not meet {r.operator}{r.version}")
    return sorted(missing), sorted(wrong)

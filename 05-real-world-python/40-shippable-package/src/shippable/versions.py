"""Version numbers: how they are written, compared and raised."""
import functools
import operator
import re
from dataclasses import dataclass

PATTERN = re.compile(r"(\d+)\.(\d+)\.(\d+)(?:(a|b|rc)(\d+))?")
PRE_ORDER = {"a": 0, "b": 1, "rc": 2}               # alpha, beta, release candidate
OPERATORS = {">=": operator.ge, "<=": operator.le, "==": operator.eq,
             "!=": operator.ne, ">": operator.gt, "<": operator.lt}


@functools.total_ordering                            # fills in <=, > and >= from == and <
@dataclass(frozen=True)
class Version:
    major: int
    minor: int
    patch: int
    pre_kind: str | None = None                      # "a", "b", "rc" or None for a final release
    pre_number: int = 0

    @classmethod
    def parse(cls, text):
        match = PATTERN.fullmatch(str(text).strip())
        if match is None:
            raise ValueError(f"version {text!r} is not like 1.2.3 or 1.2.3rc1")
        major, minor, patch, kind, number = match.groups()
        return cls(int(major), int(minor), int(patch), kind, int(number or 0))

    def _key(self):
        """Numbers compare as numbers. A pre-release (1.2.0rc1) comes BEFORE its final release (1.2.0)."""
        if self.pre_kind is None:
            return (self.major, self.minor, self.patch, 1, 0, 0)
        return (self.major, self.minor, self.patch, 0, PRE_ORDER[self.pre_kind], self.pre_number)

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() < other._key()

    def __str__(self):
        pre = f"{self.pre_kind}{self.pre_number}" if self.pre_kind else ""
        return f"{self.major}.{self.minor}.{self.patch}{pre}"

    def bump(self, part):
        """The next version. It is always a final release: 1.2.3 -> 1.2.4, 1.3.0 or 2.0.0."""
        if part == "major":
            return Version(self.major + 1, 0, 0)
        if part == "minor":
            return Version(self.major, self.minor + 1, 0)
        if part == "patch":
            return Version(self.major, self.minor, self.patch + 1)
        raise ValueError("part must be 'major', 'minor' or 'patch'")


def satisfies(spec, version):
    """Does a Python version such as (3, 13) fit a requirement such as '>=3.12,<4'?"""
    for part in spec.split(","):
        match = re.fullmatch(r"(>=|<=|==|!=|>|<)\s*(\d+(?:\.\d+)*)", part.strip())
        if match is None:
            raise ValueError(f"cannot read the requirement {part.strip()!r}")
        wanted = tuple(int(piece) for piece in match[2].split("."))
        if not OPERATORS[match[1]](tuple(version[:len(wanted)]), wanted):
            return False
    return True

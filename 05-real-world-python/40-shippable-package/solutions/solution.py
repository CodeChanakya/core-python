"""Worked answers to exercises 2, 3 and 5."""
import re


def bump(version, part):
    """Exercise 2: '1.4.7' -> '1.4.8', '1.5.0' or '2.0.0'. Only plain X.Y.Z versions are accepted."""
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version.strip())
    if match is None:
        raise ValueError(f"{version!r} is not like 1.2.3")
    major, minor, patch = (int(piece) for piece in match.groups())
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError("part must be 'major', 'minor' or 'patch'")


def parse_entry_points(data):
    """Exercise 3: [project.scripts] as a sorted list of (command, module, function)."""
    scripts = data.get("project", {}).get("scripts", {})
    found = []
    for command, target in sorted(scripts.items()):
        match = re.fullmatch(r"([A-Za-z_][\w.]*):([A-Za-z_]\w*)", target)
        if match is None:
            raise ValueError(f"{command}: {target!r} must be module:function")
        found.append((command, match[1], match[2]))
    return found


def python_ok(spec, version):
    """Exercise 5: does (3, 13) fit '>=3.12'? Supports >=, > , <=, < with commas."""
    for part in spec.split(","):
        match = re.fullmatch(r"\s*(>=|<=|>|<)\s*(\d+(?:\.\d+)*)\s*", part)
        if match is None:
            raise ValueError(f"cannot read {part.strip()!r}")
        wanted = tuple(int(piece) for piece in match[2].split("."))
        have = tuple(version[:len(wanted)])
        ok = {">=": have >= wanted, "<=": have <= wanted, ">": have > wanted, "<": have < wanted}[match[1]]
        if not ok:
            return False
    return True

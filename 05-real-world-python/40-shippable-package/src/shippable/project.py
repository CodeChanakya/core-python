"""Reading pyproject.toml and checking that it makes sense."""
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from .versions import Version, satisfies

NAME_OK = re.compile(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?")
ENTRY_OK = re.compile(r"[A-Za-z_][\w.]*:[A-Za-z_]\w*")           # module.path:function
REQUIREMENT = re.compile(r"""
    \s*(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)      # the package name
    \s*(?:\[(?P<extras>[^\]]*)\])?               # optional [extra, extra]
    \s*(?P<spec>[<>=!~][^;]*)?                   # optional version rules such as >=2.31,<3
    (?:;(?P<marker>.*))?                         # optional ; condition
""", re.VERBOSE)


def normalize_name(name):
    """PyPI treats Foo_Bar, foo-bar and foo.bar as the same project."""
    return re.sub(r"[-_.]+", "-", name).lower()


def load_pyproject(path):
    with open(path, "rb") as file:                # tomllib wants BYTES, so the file is opened with "rb"
        return tomllib.load(file)


@dataclass(frozen=True)
class Requirement:
    name: str
    extras: tuple
    spec: str
    marker: str


def parse_requirement(text):
    match = REQUIREMENT.fullmatch(text)
    if match is None:
        raise ValueError(f"cannot read the requirement {text!r}")
    extras = tuple(sorted(piece.strip() for piece in (match["extras"] or "").split(",") if piece.strip()))
    return Requirement(normalize_name(match["name"]), extras, (match["spec"] or "").replace(" ", ""),
                       (match["marker"] or "").strip())


def problems(data):
    """A list of everything wrong with a parsed pyproject.toml. An empty list means it is fine."""
    found = []
    build = data.get("build-system", {})
    if not build.get("requires"):
        found.append("[build-system] needs requires = [...]")
    if not build.get("build-backend"):
        found.append("[build-system] needs build-backend")
    project = data.get("project")
    if not isinstance(project, dict):
        return found + ["there is no [project] table"]

    name = project.get("name")
    if not isinstance(name, str) or NAME_OK.fullmatch(name) is None:
        found.append(f"project name {name!r} is not valid (use letters, digits, - _ and .)")
    if "version" not in project:
        found.append("version is missing")
    else:
        try:
            Version.parse(project["version"])
        except ValueError as error:
            found.append(str(error))
    if "requires-python" not in project:
        found.append("requires-python is missing")
    else:
        try:
            satisfies(project["requires-python"], (3, 12))
        except ValueError as error:
            found.append(str(error))

    groups = {"dependencies": project.get("dependencies", [])}
    groups.update({f"extra {extra!r}": deps for extra, deps in project.get("optional-dependencies", {}).items()})
    for label, dependencies in groups.items():
        if not isinstance(dependencies, list):
            found.append(f"{label} must be a list")
            continue
        for dependency in dependencies:
            try:
                parse_requirement(dependency)
            except (ValueError, TypeError):
                found.append(f"{label}: cannot read {dependency!r}")
    for script, target in project.get("scripts", {}).items():
        if not isinstance(target, str) or ENTRY_OK.fullmatch(target) is None:
            found.append(f"script {script!r} must be module:function, not {target!r}")
    return found


def source_packages(project_dir):
    """Names of the packages under src/ (folders that contain an __init__.py)."""
    source = Path(project_dir) / "src"
    if not source.is_dir():
        return []
    return sorted(p.name for p in source.iterdir() if (p / "__init__.py").is_file())


def check_versions(project_dir):
    """The version is written in pyproject.toml AND in __init__.py. A release with two different numbers is a bug."""
    project_dir = Path(project_dir)
    declared = load_pyproject(project_dir / "pyproject.toml")["project"]["version"]
    found = []
    for package in source_packages(project_dir):
        text = (project_dir / "src" / package / "__init__.py").read_text(encoding="utf-8")
        match = re.search(r"""^__version__\s*=\s*["']([^"']+)["']""", text, re.MULTILINE)
        if match is None:
            found.append(f"{package}/__init__.py has no __version__")
        elif match[1] != declared:
            found.append(f"pyproject.toml says {declared} but {package}/__init__.py says {match[1]}")
    return found

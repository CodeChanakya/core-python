"""A wheel is a zip file with a fixed shape. This module builds, checks, installs and removes one."""
import base64
import contextlib
import csv
import email
import hashlib
import importlib
import io
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath

from .project import load_pyproject, normalize_name, parse_requirement, problems, source_packages


class PackagingError(Exception):
    """Something is wrong with the project or the wheel."""


def safe_name(name):
    return normalize_name(name).replace("-", "_")


def wheel_filename(name, version):
    """The name pip expects: name-version-pythontag-abitag-platformtag. Pure Python is py3-none-any."""
    return f"{safe_name(name)}-{version}-py3-none-any.whl"


def record_line(path, data):
    """A RECORD row: file name, the SHA-256 hash of its bytes (url-safe base64, no padding), and its size."""
    digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")
    return [path, f"sha256={digest}", str(len(data))]


def metadata_text(project, readme):
    """METADATA uses the same format as e-mail headers, then a blank line, then the long description."""
    lines = ["Metadata-Version: 2.1", f"Name: {project['name']}", f"Version: {project['version']}"]
    if "description" in project:
        lines.append(f"Summary: {project['description']}")
    lines.append(f"Requires-Python: {project['requires-python']}")
    for author in project.get("authors", []):
        lines.append(f"Author: {author['name']}")
    for dependency in project.get("dependencies", []):
        lines.append(f"Requires-Dist: {dependency}")
    for extra, dependencies in sorted(project.get("optional-dependencies", {}).items()):
        lines.append(f"Provides-Extra: {extra}")
        lines.extend(f'Requires-Dist: {dependency}; extra == "{extra}"' for dependency in dependencies)
    if readme:
        lines.append("Description-Content-Type: text/markdown")
    return "\n".join(lines) + "\n" + ("\n" + readme if readme else "")


def build_wheel(project_dir, out_dir):
    """Turn a project folder into a .whl file and return its path."""
    project_dir, out_dir = Path(project_dir), Path(out_dir)
    pyproject = project_dir / "pyproject.toml"
    if not pyproject.is_file():
        raise PackagingError("no pyproject.toml in the project folder")
    data = load_pyproject(pyproject)
    found = problems(data)
    if found:
        raise PackagingError("pyproject.toml has problems: " + "; ".join(found))
    project = data["project"]
    if not source_packages(project_dir):
        raise PackagingError("no package found: expected src/<name>/__init__.py")

    files = {}
    for path in sorted((project_dir / "src").rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            files[PurePosixPath(path.relative_to(project_dir / "src")).as_posix()] = path.read_bytes()

    info = f"{safe_name(project['name'])}-{project['version']}.dist-info"
    readme = ""
    if isinstance(project.get("readme"), str):
        readme = (project_dir / project["readme"]).read_text(encoding="utf-8")
    files[f"{info}/METADATA"] = metadata_text(project, readme).encode("utf-8")
    files[f"{info}/WHEEL"] = ("Wheel-Version: 1.0\nGenerator: shippable (CodeChanakya)\n"
                              "Root-Is-Purelib: true\nTag: py3-none-any\n").encode("utf-8")
    scripts = project.get("scripts", {})
    if scripts:
        files[f"{info}/entry_points.txt"] = ("[console_scripts]\n" + "".join(
            f"{name} = {target}\n" for name, target in sorted(scripts.items()))).encode("utf-8")

    rows = [record_line(path, content) for path, content in sorted(files.items())]
    rows.append([f"{info}/RECORD", "", ""])                   # RECORD cannot contain its own hash
    buffer = io.StringIO()
    csv.writer(buffer, lineterminator="\n").writerows(rows)
    files[f"{info}/RECORD"] = buffer.getvalue().encode("utf-8")

    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / wheel_filename(project["name"], project["version"])
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, content in sorted(files.items()):
            entry = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))   # a fixed date: the same bytes every build
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, content)
    return target


def wheel_files(wheel):
    with zipfile.ZipFile(wheel) as archive:
        return sorted(archive.namelist())


def _record_of(archive):
    names = [n for n in archive.namelist() if n.endswith(".dist-info/RECORD")]
    if len(names) != 1:
        raise PackagingError("a wheel needs exactly one .dist-info/RECORD file")
    text = archive.read(names[0]).decode("utf-8")
    return names[0], list(csv.reader(io.StringIO(text)))


def verify_wheel(wheel):
    """Compare every file with its RECORD row. Returns a list of problems; an empty list means it is intact."""
    found = []
    with zipfile.ZipFile(wheel) as archive:
        record_name, rows = _record_of(archive)
        listed = set()
        for row in rows:
            path = row[0]
            listed.add(path)
            if path == record_name:
                continue
            if path not in archive.namelist():
                found.append(f"{path} is listed in RECORD but missing from the wheel")
            elif record_line(path, archive.read(path)) != row:
                found.append(f"{path} does not match its recorded hash or size")
        found.extend(f"{n} is in the wheel but not in RECORD" for n in sorted(set(archive.namelist()) - listed))
    return found


def metadata_of(wheel):
    """The METADATA headers as a dict (first value of each)."""
    with zipfile.ZipFile(wheel) as archive:
        name = next(n for n in archive.namelist() if n.endswith(".dist-info/METADATA"))
        message = email.message_from_string(archive.read(name).decode("utf-8"))
    return {key: message[key] for key in message.keys()}


def _check_member_name(name):
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name.split("/")[0]:
        raise PackagingError(f"unsafe path inside the wheel: {name!r}")


def install_wheel(wheel, target):
    """Check the wheel, then unpack it into `target` (a folder like site-packages). Returns the names written."""
    found = verify_wheel(wheel)
    if found:
        raise PackagingError("refusing to install: " + "; ".join(found))
    target = Path(target)
    with zipfile.ZipFile(wheel) as archive:
        names = sorted(n for n in archive.namelist() if not n.endswith("/"))
        for name in names:
            _check_member_name(name)
        for name in names:
            destination = target / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(archive.read(name))
    importlib.invalidate_caches()                              # so Python notices the new folders
    return names


def installed(target):
    """{name: version} for every .dist-info folder in `target`."""
    found = {}
    for info in sorted(Path(target).glob("*.dist-info")):
        message = email.message_from_string((info / "METADATA").read_text(encoding="utf-8"))
        found[normalize_name(message["Name"])] = message["Version"]
    return found


def uninstall(target, name):
    """Delete exactly the files listed in RECORD, and any folders that become empty. Returns how many files went."""
    target = Path(target)
    info = next((i for i in target.glob("*.dist-info") if normalize_name(i.name.split("-")[0]) == normalize_name(name)), None)
    if info is None:
        raise PackagingError(f"{name} is not installed")
    with open(info / "RECORD", encoding="utf-8", newline="") as file:
        paths = [row[0] for row in csv.reader(file)]
    removed = 0
    for path in paths:
        _check_member_name(path)
        file = target / path
        if file.is_file():
            file.unlink()
            removed += 1
    for folder in sorted({p for path in paths for p in (target / path).parents if p != target and target in p.parents},
                         key=lambda p: len(p.parts), reverse=True):
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    importlib.invalidate_caches()
    return removed


@contextlib.contextmanager
def imported_from(target):
    """Make `target` importable inside the block, then forget everything that was imported from it."""
    target = Path(target).resolve()
    sys.path.insert(0, str(target))
    importlib.invalidate_caches()
    try:
        yield
    finally:
        sys.path.remove(str(target))
        for name, module in list(sys.modules.items()):
            location = getattr(module, "__file__", None)
            if location and Path(location).resolve().is_relative_to(target):
                del sys.modules[name]
        importlib.invalidate_caches()

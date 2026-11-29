"""Walks through the whole journey: check, build, verify, install, import, run, uninstall."""
import importlib.metadata
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

from shippable import project, versions, wheel

EXAMPLE = Path(__file__).resolve().parent.parent / "example"


def main():
    print("1. The project file")
    data = project.load_pyproject(EXAMPLE / "pyproject.toml")
    info = data["project"]
    print("   name           :", info["name"])
    print("   version        :", info["version"])
    print("   requires-python:", info["requires-python"])
    print("   command        :", info["scripts"])
    print("   extras         :", {k: v for k, v in info["optional-dependencies"].items()})
    print("   build backend  :", data["build-system"]["build-backend"])
    print("   problems found :", project.problems(data))
    print("   packages in src:", project.source_packages(EXAMPLE))
    print()

    print("2. Version numbers are not text")
    V = versions.Version.parse
    print("   '1.10.0' < '1.9.0' as text    :", "1.10.0" < "1.9.0")
    print("   1.10.0 < 1.9.0 as versions    :", V("1.10.0") < V("1.9.0"))
    shuffled = ["1.0.0", "1.0.0rc1", "0.9.9", "1.0.0b2", "1.0.0a1", "1.0.0rc2"]
    print("   oldest to newest              :", [str(v) for v in sorted(map(V, shuffled))])
    print("   bump 1.4.7 by patch/minor/major:", [str(V("1.4.7").bump(p)) for p in ("patch", "minor", "major")])
    print("   Python 3.12 / 3.13 / 3.11 fit '>=3.12,<4':", [versions.satisfies(">=3.12,<4", v) for v in [(3, 12), (3, 13), (3, 11)]])
    print()

    print("3. Mistakes in a project file are found before building")
    bad = {"build-system": {"requires": ["setuptools"]},
           "project": {"name": "bad name!", "version": "1.2", "dependencies": ["requests>=2", "??"],
                       "scripts": {"tool": "tool.main"}}}
    for line in project.problems(bad):
        print("   -", line)
    print("   a requirement, read apart:", project.parse_requirement("Requests[security] >= 2.31, < 3 ; python_version >= '3.8'"))
    print()

    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)

        print("4. Building a wheel")
        built = wheel.build_wheel(EXAMPLE, folder / "dist")
        print("   file name:", built.name)
        for name in wheel.wheel_files(built):
            print("     ", name)
        meta = wheel.metadata_of(built)
        print("   METADATA :", {k: meta[k] for k in ("Name", "Version", "Requires-Python")})
        print("   a RECORD row for b'print(1)\\n':", wheel.record_line("pkg/a.py", b"print(1)\n"))
        print("   building twice gives the same bytes:", built.read_bytes() == wheel.build_wheel(EXAMPLE, folder / "again").read_bytes())
        print()

        print("5. Checking a wheel")
        print("   problems in the new wheel:", wheel.verify_wheel(built))
        tampered = folder / "tampered.whl"
        with zipfile.ZipFile(built) as source, zipfile.ZipFile(tampered, "w") as target:
            for item in source.infolist():
                content = source.read(item.filename)
                if item.filename == "wordtools/core.py":
                    content = content.replace(b"lower()", b"upper()")
                target.writestr(item, content)
        for line in wheel.verify_wheel(tampered):
            print("   tampered copy:", line)
        try:
            wheel.install_wheel(tampered, folder / "never")
        except wheel.PackagingError as error:
            print("   installing it   :", "refused" if "refusing" in str(error) else error)
        print()

        print("6. Installing, importing and running")
        site = folder / "site-packages"
        try:
            import wordtools  # noqa: F401
        except ModuleNotFoundError as error:
            print("   before installing:", error)
        names = wheel.install_wheel(built, site)
        print("   files written    :", len(names), "| installed:", wheel.installed(site))
        with wheel.imported_from(site):
            import wordtools
            print("   import works     :", wordtools.__version__, wordtools.slugify("Hello, World!"))
            print("   metadata version :", importlib.metadata.version("wordtools"))
            (command,) = importlib.metadata.entry_points(group="console_scripts", name="wordtools")
            print("   command found    :", command.name, "->", command.value)
            print("   running it       :")
            code = command.load()(["the", "cat", "and", "the", "hat", "--top", "2"])
            print("   exit code        :", code)
        try:
            import wordtools  # noqa: F401,F811
        except ModuleNotFoundError:
            print("   outside the block, the import fails again: the folder is no longer on sys.path")
        print()

        print("7. A wheel cannot write outside its folder")
        evil = folder / "evil-1.0.0-py3-none-any.whl"
        with zipfile.ZipFile(evil, "w") as archive:
            rows = []
            for name, content in [("evil/__init__.py", b""), ("../escaped.txt", b"gotcha")]:
                archive.writestr(name, content)
                rows.append(",".join(wheel.record_line(name, content)))
            archive.writestr("evil-1.0.0.dist-info/RECORD", "\n".join(rows + ["evil-1.0.0.dist-info/RECORD,,"]) + "\n")
        try:
            wheel.install_wheel(evil, folder / "safe")
        except wheel.PackagingError as error:
            print("   refused:", error)
        print("   escaped.txt was created:", (folder / "escaped.txt").exists())
        print()

        print("8. Uninstalling")
        print("   files removed:", wheel.uninstall(site, "wordtools"))
        print("   left in site-packages:", sorted(p.name for p in site.iterdir()), "| installed:", wheel.installed(site))
        try:
            wheel.uninstall(site, "wordtools")
        except wheel.PackagingError as error:
            print("   again:", error)
        print()

        print("9. The version must agree everywhere")
        print("   example project:", project.check_versions(EXAMPLE) or "versions agree")
        copy = folder / "copy"
        shutil.copytree(EXAMPLE, copy)
        text = (copy / "pyproject.toml").read_text(encoding="utf-8")
        (copy / "pyproject.toml").write_text(text.replace('version = "0.3.0"', 'version = "0.4.0"'), encoding="utf-8")
        for line in project.check_versions(copy):
            print("   after editing one place:", line)
        (copy / "pyproject.toml").write_text(text.replace("[project]", "[projekt]"), encoding="utf-8")
        try:
            wheel.build_wheel(copy, folder / "x")
        except wheel.PackagingError as error:
            print("   a broken project file :", error)


if __name__ == "__main__":
    main()

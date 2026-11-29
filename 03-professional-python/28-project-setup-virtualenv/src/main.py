"""Sets up a whole project in a temporary folder, from scaffold to virtual environment."""
import tempfile
from pathlib import Path

import projectsetup as ps

REQUIREMENTS = """\
# web
requests==2.31.0
Flask_SQLAlchemy>=3.0      # name written with an underscore
pytest~=8.1.0
rich
flask-sqlalchemy==3.1.1
numpy>>1.0
"""

INSTALLED = {"requests": "2.31.0", "flask-sqlalchemy": "2.5.1", "pytest": "8.1.7"}


def main():
    print("1. Reading requirements.txt")
    found, problems = ps.parse_text(REQUIREMENTS)
    for r in found:
        print(f"   {r.name:<18} {r.operator or '(any)':<7} {r.version or ''}".rstrip())
    for problem in problems:
        print("   problem:", problem)
    print("   not pinned to an exact version:", ps.unpinned(found))
    print()

    print("2. Versions are numbers, not text")
    print("   '1.10' < '1.9' as text   :", "1.10" < "1.9", "(wrong)")
    print("   (1, 10) < (1, 9) as tuple:", ps.version_tuple("1.10") < ps.version_tuple("1.9"), "(right)")
    for text, installed in (("pytest~=8.1.0", "8.1.7"), ("pytest~=8.1.0", "8.2.0"), ("rich>=13", "13.0")):
        r = ps.parse_line(text)
        print(f"   {text:<16} with {installed:<7} -> {ps.satisfies(r, installed)}")
    print()

    print("3. Does the installed set match?")
    missing, wrong = ps.check_installed(found, INSTALLED)
    print("   missing:", missing)
    for line in wrong:
        print("   wrong  :", line)
    print()

    with tempfile.TemporaryDirectory() as folder:
        print("4. Scaffolding a project")
        created = ps.create_project(folder, "budget_app", ps.to_text(found))
        for name in created:
            print("   created", name)
        project = Path(folder) / "budget_app"
        print("   requirements.txt now holds:")
        for line in (project / "requirements.txt").read_text(encoding="utf-8").splitlines():
            print("     ", line)
        print()

        print("5. Creating a virtual environment")
        env = ps.create_venv(project / ".venv")
        print("   is it a virtual environment?", ps.is_venv(env))
        print("   is the project folder one?  ", ps.is_venv(project))
        config = ps.read_config(env)
        print("   pyvenv.cfg has the keys we expect:", {"home", "include-system-site-packages", "version"} <= set(config))
        print("   system packages visible?", config["include-system-site-packages"])
        print("   its Python exists:", ps.python_in(env).exists())
        try:
            ps.create_venv(env)
        except FileExistsError:
            print("   creating it again is refused")
        print()

    print("6. Activating, written for each shell")
    for shell in ("bash", "fish", "powershell", "cmd"):
        print(f"   {shell:<11}{ps.activation_command('.venv', shell)}")
    print()

    print("7. Are we inside one right now?")
    print("   prefix /usr, base /usr             -> inside one?", ps.in_virtualenv("/usr", "/usr"))
    print("   prefix /work/app/.venv, base /usr  -> inside one?", ps.in_virtualenv("/work/app/.venv", "/usr"))
    print("   (main.py does not print the answer for this very run: it depends on how you started it)")
    print("After the with block the folder is gone:", not Path(folder).exists())


if __name__ == "__main__":
    main()

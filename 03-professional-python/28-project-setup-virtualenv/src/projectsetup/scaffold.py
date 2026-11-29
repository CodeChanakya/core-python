"""Creating the folder layout every Python project starts with."""
from pathlib import Path

GITIGNORE = """.venv/
__pycache__/
*.pyc
.env
"""


def create_project(root, name, requirements_text=""):
    """Create `root/name` with src, tests, README, requirements.txt and .gitignore.
    Returns the sorted list of files created, relative to the project folder."""
    if not name.isidentifier() or name != name.lower():
        raise ValueError("a project name must be lower case and usable as a Python name, like 'budget_app'")
    project = Path(root) / name
    if project.exists() and any(project.iterdir()):
        raise FileExistsError(f"{project} already exists and is not empty")

    files = {
        "README.md": f"# {name}\n\nDescribe what {name} does.\n\n## Set up\n\n```\npython -m venv .venv\npip install -r requirements.txt\n```\n",
        "requirements.txt": requirements_text,
        ".gitignore": GITIGNORE,
        f"src/{name}/__init__.py": f'"""{name}."""\n',
        "tests/test_smoke.py": f"import unittest\n\nimport {name}\n\n\nclass SmokeTest(unittest.TestCase):\n"
                               f"    def test_imports(self):\n        self.assertTrue({name}.__doc__)\n",
    }
    for relative, text in files.items():
        target = project / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return sorted(files)

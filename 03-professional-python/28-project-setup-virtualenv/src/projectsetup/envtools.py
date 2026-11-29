"""Creating and inspecting a virtual environment, using the standard venv module."""
import sys
import venv
from pathlib import Path


def create_venv(path):
    """Create a virtual environment at `path`. with_pip=False keeps it fast and needs no network.
    Real projects usually leave pip on: `python -m venv .venv` does that for you."""
    path = Path(path)
    if path.exists() and any(path.iterdir()):
        raise FileExistsError(f"{path} already exists and is not empty")
    venv.EnvBuilder(with_pip=False, clear=False).create(path)
    return path


def is_venv(path):
    """A folder is a virtual environment when it contains a pyvenv.cfg file."""
    return (Path(path) / "pyvenv.cfg").is_file()


def read_config(path):
    """pyvenv.cfg is plain 'key = value' lines. Returns them as a dict."""
    config = {}
    for line in (Path(path) / "pyvenv.cfg").read_text(encoding="utf-8").splitlines():
        key, equals, value = line.partition("=")
        if equals:
            config[key.strip()] = value.strip()
    return config


def python_in(path, windows=None):
    """Where the environment's own Python is. Windows uses Scripts/python.exe; others use bin/python."""
    if windows is None:
        windows = sys.platform == "win32"
    folder, name = ("Scripts", "python.exe") if windows else ("bin", "python")
    return Path(path) / folder / name


def in_virtualenv(prefix=None, base_prefix=None):
    """True when Python is running inside a virtual environment: its prefix differs from the base one."""
    prefix = sys.prefix if prefix is None else prefix
    base_prefix = sys.base_prefix if base_prefix is None else base_prefix
    return prefix != base_prefix


def activation_command(path, shell="bash"):
    """The command a person types to activate the environment. Names the right file for each shell."""
    path = str(path)
    if shell in ("bash", "zsh"):
        return f"source {path}/bin/activate"
    if shell == "fish":
        return f"source {path}/bin/activate.fish"
    if shell == "powershell":
        return f"{path}\\Scripts\\Activate.ps1"
    if shell == "cmd":
        return f"{path}\\Scripts\\activate.bat"
    raise ValueError(f"unknown shell: {shell!r}")

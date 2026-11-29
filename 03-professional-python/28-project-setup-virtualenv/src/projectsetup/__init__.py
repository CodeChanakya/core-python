"""projectsetup: tools around virtual environments and requirements.txt (standard library only)."""
from .envtools import activation_command, create_venv, in_virtualenv, is_venv, python_in, read_config
from .requirements import (Requirement, check_installed, normalise_name, parse_line, parse_text,
                           satisfies, to_text, unpinned, version_tuple)
from .scaffold import create_project

__all__ = ["activation_command", "create_venv", "in_virtualenv", "is_venv", "python_in", "read_config",
           "Requirement", "check_installed", "normalise_name", "parse_line", "parse_text",
           "satisfies", "to_text", "unpinned", "version_tuple", "create_project"]

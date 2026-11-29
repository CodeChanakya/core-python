"""Run the type checker and the linter as programs and turn their output into data."""
import json
import re
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # the folder that holds pyproject.toml
MYPY_LINE = re.compile(
    r"^(?P<path>.+?):(?P<line>\d+): (?P<level>error|warning): (?P<message>.*?)(?:  \[(?P<code>[a-z-]+)\])?$"
)


class ToolMissing(RuntimeError):
    """mypy or ruff is not installed."""


@dataclass(frozen=True, order=True)
class Finding:
    tool: str
    path: str
    line: int
    code: str
    message: str


def _run(command: list[str], tool: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=False)
    if "No module named" in result.stderr + result.stdout:
        raise ToolMissing(f"{tool} is not installed: python -m pip install -r requirements-dev.txt")
    return result


def run_mypy(paths: Sequence[str]) -> list[Finding]:
    """Check files or folders (relative to the project root) with the settings in pyproject.toml."""
    with tempfile.TemporaryDirectory() as cache:
        command = [sys.executable, "-m", "mypy", "--config-file", "pyproject.toml", "--show-error-codes",
                   "--no-error-summary", "--no-pretty", "--no-color-output", "--cache-dir", cache, *paths]
        result = _run(command, "mypy")
    if result.returncode not in (0, 1):
        raise RuntimeError(f"mypy failed to run:\n{result.stdout}{result.stderr}")
    found = []
    for text in result.stdout.splitlines():
        match = MYPY_LINE.match(text)
        if match:
            path = match["path"].replace("\\", "/")
            found.append(Finding("mypy", path, int(match["line"]), match["code"] or "?", match["message"]))
    return sorted(found)


def run_ruff(paths: Sequence[str]) -> list[Finding]:
    command = [sys.executable, "-m", "ruff", "check", "--config", "pyproject.toml", "--output-format", "json",
               "--no-cache", *paths]
    result = _run(command, "ruff")
    if result.returncode not in (0, 1):
        raise RuntimeError(f"ruff failed to run:\n{result.stdout}{result.stderr}")
    found = []
    for item in json.loads(result.stdout or "[]"):
        path = Path(item["filename"]).resolve().relative_to(ROOT.resolve()).as_posix()
        found.append(Finding("ruff", path, int(item["location"]["row"]), item.get("code") or "?", str(item["message"])))
    return sorted(found)


def summary(findings: Sequence[Finding]) -> list[str]:
    """One short line per finding: 'file:line code'. The words differ between tool versions, the codes do not."""
    return [f"{finding.path}:{finding.line} {finding.code}" for finding in findings]

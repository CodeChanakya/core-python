"""Run the acceptance tests against your code and print the correctness part of the grade.

    python3 grade.py                      grades the reference solution (src/)
    LIBRARY_SRC=starter python3 grade.py  grades YOUR code (starter/)       (Windows PowerShell: $env:LIBRARY_SRC="starter")
"""
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def points(passed, total, out_of=40):
    """The correctness points: out_of x passed / total, rounded to the nearest whole point."""
    return 0 if total == 0 else (out_of * passed * 2 + total) // (total * 2)


def parse(output):
    """(passed, total) from pytest's last line."""
    passed = sum(int(n) for n in re.findall(r"(\d+) passed", output))
    failed = sum(int(n) for n in re.findall(r"(\d+) (?:failed|error)", output))
    return passed, passed + failed


def main():
    source = os.environ.get("LIBRARY_SRC", "src")
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider", "tests"],
                         cwd=HERE, capture_output=True, text=True, check=False, env={**os.environ, "LIBRARY_SRC": source})
    passed, total = parse(run.stdout)
    print(f"code graded : {source}/")
    print(f"tests passed: {passed} of {total}")
    print(f"correctness : {points(passed, total)} of 40 points")
    print("The other 60 points (design, errors, your own tests, readability) are graded by you and a friend with RUBRIC.md.")
    return 0 if total and passed == total else 1


if __name__ == "__main__":
    sys.exit(main())

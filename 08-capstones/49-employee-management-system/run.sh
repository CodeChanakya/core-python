#!/usr/bin/env bash
# Runs this program.
#   ./run.sh              run it
#   ./run.sh --check      run it and compare the output with expected-output.txt
#   ./run.sh --test       run the tests
#   ./run.sh --solutions  run the tests of the solutions
set -euo pipefail
cd "$(dirname "$0")"

# Use python3 if there is one, otherwise python. Set PYTHON=... to choose another.
PY="${PYTHON:-}"
if [ -z "$PY" ]; then
    if command -v python3 >/dev/null 2>&1; then PY=python3; else PY=python; fi
fi
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' || {
    echo "Python 3.12 or newer is needed. Found: $("$PY" --version 2>&1)" >&2
    exit 1
}

export PYTHONPATH=src
export PYTHONDONTWRITEBYTECODE=1
export PYTHONIOENCODING=utf-8

case "${1:-}" in
    --check)
        "$PY" src/main.py | tr -d "\r" | diff - expected-output.txt \
            && echo "OK: output matches expected-output.txt"
        ;;
    --test)
        "$PY" -c 'import pytest' 2>/dev/null || {
            echo "pytest is needed: $PY -m pip install -r ../../requirements-dev.txt" >&2
            exit 1
        }
        "$PY" -m pytest -p no:cacheprovider -v tests 2>&1 | tail -n 40
        test "${PIPESTATUS[0]}" -eq 0
        ;;
    --solutions)
        "$PY" -c 'import pytest' 2>/dev/null || {
            echo "pytest is needed: $PY -m pip install -r ../../requirements-dev.txt" >&2
            exit 1
        }
        "$PY" -m pytest -p no:cacheprovider -q solutions
        ;;
    "")
        "$PY" src/main.py
        ;;
    *)
        echo "Unknown option: $1" >&2
        echo "Use --check, --test or --solutions, or no option to run the program." >&2
        exit 2
        ;;
esac

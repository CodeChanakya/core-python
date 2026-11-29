"""Prints the environment report.

Run it with:  python3 src/main.py
It exits with status 0 when everything is ready and 1 when something is not.
"""
import sys

from env_doctor import format_report, run_checks

checks = run_checks()
for line in format_report(checks):
    print(line)

# The exit status is how a program tells the shell whether it worked.
sys.exit(0 if all(check.ok for check in checks) else 1)

"""Runs the ATM at the keyboard.

Run it with:  python3 src/main.py
Or play back a script of typed lines:  python3 src/main.py < sample-input.txt
"""
import sys

from atm import run_atm

# When the lines come from a file instead of a keyboard, echo them, so the
# output reads like a real conversation.
run_atm(input, print, echo=not sys.stdin.isatty())

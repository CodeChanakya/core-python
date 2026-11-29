"""Lets `python -m wordtools ...` work like the `wordtools` command."""
import sys

from .cli import main

sys.exit(main())

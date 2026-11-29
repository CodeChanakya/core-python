"""Makes `python -m converter 5 km mile` work."""
import sys

from .cli import run

print(run(sys.argv[1:]))

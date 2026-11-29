import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text("first line\n", encoding="utf-8")
    with open(path) as file:                 # no mode given, so 'r' (read)
        file.write("second line\n")

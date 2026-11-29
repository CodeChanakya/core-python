import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    with open(path, encoding="utf-8") as file:
        print("Lines:", len(file.readlines()))
        print("Content the second time:", repr(file.read()))

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    file = open(path, "w", encoding="utf-8")
    file.write("important text")
    print("Written, but is the file closed?", file.closed)
    print("What a second reader sees:", repr(path.read_text()))
    file.close()
    print("After close():", repr(path.read_text()))

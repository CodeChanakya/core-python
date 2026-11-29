import tempfile
import tomllib
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "pyproject.toml"
    path.write_text('[project]\nname = "demo"\n', encoding="utf-8")

    try:
        with open(path, encoding="utf-8") as file:
            tomllib.load(file)
    except TypeError as error:
        print("TypeError:", error)

    with open(path, "rb") as file:
        print("opened with 'rb':", tomllib.load(file))

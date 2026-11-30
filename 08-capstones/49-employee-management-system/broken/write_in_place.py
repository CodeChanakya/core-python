import json
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "staff.json"
    path.write_text(json.dumps({"employees": ["Asha", "Ravi"]}), encoding="utf-8")

    try:
        with open(path, "w", encoding="utf-8") as handle:          # opening for writing EMPTIES the file at once
            handle.write('{"employees": ["Asha", ')
            raise OSError("power cut")
    except OSError as error:
        print("the write failed:", error)

    print("the file now holds:", repr(path.read_text(encoding="utf-8")))
    print("The old data is gone and the new data is half written. Write a temporary file, then os.replace() it.")

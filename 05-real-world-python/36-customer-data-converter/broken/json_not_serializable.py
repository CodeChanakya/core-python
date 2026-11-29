import json
from datetime import date

record = {"name": "Ann", "joined": date(2026, 3, 2)}
try:
    print(json.dumps(record))
except TypeError as error:
    print("TypeError:", error)
print("With a default hook:", json.dumps(record, default=lambda value: value.isoformat()))

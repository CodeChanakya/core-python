import csv
import io

raw = b"\xef\xbb\xbfid,name\n1,Ann\n"
text = raw.decode("utf-8")
rows = list(csv.DictReader(io.StringIO(text)))
print("header read with utf-8     :", list(rows[0].keys()))
try:
    print(rows[0]["id"])
except KeyError as error:
    print("KeyError:", error)
clean = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
print("header read with utf-8-sig :", list(clean[0].keys()))

import csv
import io

rows = list(csv.DictReader(io.StringIO("name,age\nAnn,9\nBob,25\nCy,100\n")))
print("ages as read     :", [row["age"] for row in rows])
print("two ages added   :", rows[0]["age"] + rows[1]["age"])
print("sorted by age    :", [row["name"] for row in sorted(rows, key=lambda r: r["age"])])
print("sorted as numbers:", [row["name"] for row in sorted(rows, key=lambda r: int(r["age"]))])

"""Runs the whole conversion on a fixed CSV with eleven rows, six of them bad."""
import json
import tempfile
from datetime import date
from decimal import Decimal
from pathlib import Path

import converter as c

CSV_TEXT = """\
id,name,email,age,city,joined
1,Alice Johnson,alice@example.com,34,Paris,2024-01-15
2,"Smith, Bob",bob@example.com,28,London,2023-11-02
3,José Álvarez,jose@example.com,41,Madrid,2022-06-30
4,"Carla ""CJ"" Jones",carla@example.com,not a number,Paris,2025-02-01
5,Dan,dan-at-example.com,30,Berlin,2024-05-05
6,Eve Adams,eve@example.com,27,London,2024-13-01
7, Grace Kim ,grace@example.com, 36 ,Seoul,2023-03-09
2,Second Bob,bob2@example.com,29,London,2024-01-01
,No Id,noid@example.com,25,Paris,2024-01-01
10,Zoë Müller,zoe@example.com,52,Berlin,2021-09-21
11,Short Row
"""


def main():
    print("1. Reading the CSV")
    customers, rejects = c.parse_csv(CSV_TEXT)
    print(f"   {len(customers)} good rows, {len(rejects)} rejected")
    for number, reason in rejects:
        print(f"   row {number:2}: {reason}")
    print()

    print("2. The good rows (a comma in a name and accents survive)")
    for customer in customers:
        print(f"   {customer.id:2} {customer.name:15} {customer.age:3} {customer.city:7} {customer.joined}")
    print()

    print("3. As JSON (first two customers)")
    print(c.customers_to_json(customers[:2]))
    print()

    print("4. What JSON changes on the way")
    original = {"id": 1, "tags": ("a", "b"), "price": None, "ok": True, 7: "seven"}
    print("   before:", original)
    print("   after :", c.round_trip(original))
    print("   tuple became a list, None became null and back, and the key 7 became the text '7'")
    print()

    print("5. Things JSON cannot store by itself")
    data = {"day": date(2026, 3, 2), "price": Decimal("19.99"), "tags": {"b", "a"}}
    try:
        json.dumps(data)
    except TypeError as error:
        print("   plain dumps :", error)
    print("   with default:", c.dump_any(data))
    print()

    print("6. Bad JSON")
    for label, text in [("single quotes", "{'name': 'Alice'}"), ("not a list", '{"id": 1}'),
                        ("bad item", '[{"id": "x", "name": "A"}]'), ("empty", "")]:
        try:
            c.customers_from_json(text)
        except json.JSONDecodeError as error:
            print(f"   {label:14}: JSONDecodeError at line {error.lineno}, column {error.colno}")
        except ValueError as error:
            print(f"   {label:14}: ValueError: {error}")
    print()

    print("7. Writing CSV that survives a comma and a quote")
    tricky = [c.Customer(1, 'Smith, "Jo"', "jo@example.com", 40, "Rome", date(2024, 1, 1))]
    text = c.customers_to_csv(tricky)
    print("   " + text.splitlines()[1])
    again, _ = c.parse_csv(text)
    print("   read back unchanged:", again == tricky)
    other, _ = c.parse_csv("id;name;email;age;city;joined\n1;Ann;a@b.co;30;Oslo;2024-01-01\n", delimiter=";")
    print("   semicolon file:", other[0].name, other[0].city)
    print()

    print("8. Converting files")
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        source = folder / "customers.csv"
        source.write_text(CSV_TEXT, encoding="utf-8")
        count, bad = c.convert_file(source, folder / "customers.json")
        print(f"   csv to json: {count} written, {len(bad)} rejected")
        count, _ = c.convert_file(folder / "customers.json", folder / "copy.csv")
        print(f"   json to csv: {count} written")
        copy, _ = c.parse_csv((folder / "copy.csv").read_text(encoding="utf-8"))
        print("   same customers after both trips:", copy == customers)
        excel = folder / "excel.csv"
        excel.write_bytes(b"\xef\xbb\xbf" + CSV_TEXT.encode("utf-8"))
        print("   Excel file with a marker at the start:", c.convert_file(excel, folder / "excel.json")[0], "written")
        try:
            c.convert_file(source, folder / "out.txt")
        except ValueError as error:
            print("   unknown pair:", error)
    print()

    print("9. Questions about the data")
    print("   per city   :", c.by_city(customers))
    print("   average age:", c.average_age(customers), "| of nothing:", c.average_age([]))


if __name__ == "__main__":
    main()

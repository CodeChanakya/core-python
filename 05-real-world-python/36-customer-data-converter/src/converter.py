"""Convert customer data between CSV and JSON, rejecting bad rows with a reason."""
import csv
import io
import json
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

FIELDS = ["id", "name", "email", "age", "city", "joined"]


@dataclass(frozen=True)
class Customer:
    id: int
    name: str
    email: str
    age: int
    city: str
    joined: date

    def to_record(self):
        """A plain dict that JSON and CSV can store. A date becomes the text 2024-01-15."""
        return {"id": self.id, "name": self.name, "email": self.email, "age": self.age,
                "city": self.city, "joined": self.joined.isoformat()}


def from_row(row):
    """Build a Customer from a dict of text, or raise ValueError that says what is wrong."""
    missing = [name for name in FIELDS if row.get(name) is None]
    if missing:
        raise ValueError("missing columns: " + ", ".join(missing))
    if None in row:                                    # DictReader keeps extra cells under the key None
        raise ValueError("too many columns")
    values = {name: row[name].strip() for name in FIELDS}

    if not values["id"]:
        raise ValueError("id is missing")
    try:
        number = int(values["id"])
    except ValueError:
        raise ValueError(f"id {values['id']!r} is not a whole number") from None
    if not values["name"]:
        raise ValueError("name is missing")
    email = values["email"]
    if " " in email or "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError(f"email {email!r} needs an @ and a dot after it")
    try:
        age = int(values["age"])
    except ValueError:
        raise ValueError(f"age {values['age']!r} is not a whole number") from None
    if not 0 <= age <= 120:
        raise ValueError(f"age {age} is outside 0 to 120")
    if not values["city"]:
        raise ValueError("city is missing")
    try:
        joined = datetime.strptime(values["joined"], "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"joined {values['joined']!r} is not a date (use YYYY-MM-DD)") from None
    return Customer(number, values["name"], email, age, values["city"], joined)


def parse_csv(text, delimiter=","):
    """Return (customers, rejects). Each reject is (row number, reason). Row 1 is the first data row."""
    reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)
    absent = [name for name in FIELDS if name not in (reader.fieldnames or [])]
    if absent:
        raise ValueError("header is missing: " + ", ".join(absent))
    good, rejects, seen = [], [], set()
    for number, row in enumerate(reader, start=1):
        try:
            customer = from_row(row)
            if customer.id in seen:
                raise ValueError(f"id {customer.id} appeared before")
        except ValueError as error:
            rejects.append((number, str(error)))
            continue
        seen.add(customer.id)
        good.append(customer)
    return good, rejects


def customers_to_csv(customers):
    """csv.DictWriter adds quotes only where needed (a comma, a quote or a new line inside a value)."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(customer.to_record() for customer in customers)
    return buffer.getvalue()


def customers_to_json(customers):
    """sort_keys gives the same text every time. ensure_ascii=False keeps Jose with its accent."""
    return json.dumps([c.to_record() for c in customers], indent=2, sort_keys=True, ensure_ascii=False)


def customers_from_json(text):
    """Read JSON text. A wrong structure raises ValueError; broken JSON raises json.JSONDecodeError (a ValueError)."""
    data = json.loads(text)
    if not isinstance(data, list):
        raise ValueError("expected a list of customers")
    customers = []
    for position, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"item {position} is not an object")
        row = {key: "" if value is None else str(value) for key, value in item.items()}
        try:
            customers.append(from_row(row))
        except ValueError as error:
            raise ValueError(f"item {position}: {error}") from None
    return customers


def json_default(value):
    """The hook json.dumps calls for anything it cannot save itself."""
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)                              # text keeps every digit; a float would not
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    raise TypeError(f"cannot save a {type(value).__name__} as JSON")


def dump_any(data):
    return json.dumps(data, default=json_default, sort_keys=True)


def round_trip(value):
    """Save to JSON and load again, to see what JSON changes along the way."""
    return json.loads(json.dumps(value))


def convert_file(source, target):
    """.csv to .json or .json to .csv. Returns (customers written, rejects)."""
    source, target = Path(source), Path(target)
    if source.suffix == ".csv" and target.suffix == ".json":
        text = source.read_text(encoding="utf-8-sig")  # utf-8-sig drops the invisible marker Excel adds
        customers, rejects = parse_csv(text)
        target.write_text(customers_to_json(customers) + "\n", encoding="utf-8")
    elif source.suffix == ".json" and target.suffix == ".csv":
        customers, rejects = customers_from_json(source.read_text(encoding="utf-8")), []
        with open(target, "w", encoding="utf-8", newline="") as file:   # newline="" is what csv expects
            file.write(customers_to_csv(customers))
    else:
        raise ValueError("convert from .csv to .json or from .json to .csv")
    return len(customers), rejects


def by_city(customers):
    return dict(sorted(Counter(c.city for c in customers).items()))


def average_age(customers):
    if not customers:
        return None
    return round(sum(c.age for c in customers) / len(customers), 1)

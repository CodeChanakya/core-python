# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 csv_numbers_are_text.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Treating CSV values as numbers

`csv_numbers_are_text.py`

```text
ages as read     : ['9', '25', '100']
two ages added   : 925
sorted by age    : ['Cy', 'Bob', 'Ann']
sorted as numbers: ['Ann', 'Bob', 'Cy']
```

The `csv` module hands back text only. `"9" + "25"` is `"925"`, and sorting the text puts `"100"` before `"9"`. Convert with `int(...)` or `float(...)`, and reject rows where that fails, as `from_row` does.

## Saving a date as JSON

`json_not_serializable.py`

```text
TypeError: Object of type date is not JSON serializable
With a default hook: {"name": "Ann", "joined": "2026-03-02"}
```

JSON has only text, numbers, booleans, null, lists and objects. A `date` is none of them, so `dumps` raises `TypeError`. Convert it first, or give `dumps` a `default=` function.

## An invisible marker at the start of the file

`excel_marker.py`

```text
header read with utf-8     : ['\ufeffid', 'name']
KeyError: 'id'
header read with utf-8-sig : ['id', 'name']
```

Excel can save CSV with three hidden bytes at the start (a byte order mark). Read as plain `utf-8`, they stick to the first column name, so `"id"` becomes `"\ufeffid"` and the lookup fails. Read with `encoding="utf-8-sig"`.

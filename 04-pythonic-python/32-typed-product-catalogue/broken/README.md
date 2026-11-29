# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 shared_list.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A list as a default value

`shared_list.py`

```text
ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory
```

A plain `[]` default would be shared by every object, so adding to one basket would change all of them. `dataclass` refuses it at class creation. Use `field(default_factory=list)`, which builds a fresh list each time.

## A field without a default after one with a default

`field_order.py`

```text
TypeError: non-default argument 'price' follows default argument 'name'
```

Python needs every field after the first default to have a default too, otherwise a call like `Item("pen")` would not know which value is missing. Put the required fields first.

## Assigning to a frozen dataclass

`changing_a_frozen_value.py`

```text
FrozenInstanceError: cannot assign to field 'x'
```

`frozen=True` blocks assignment after creation. To "change" it, make a new one with `dataclasses.replace(p, x=10)`.

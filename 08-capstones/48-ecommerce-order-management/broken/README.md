# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 oversell.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Checking stock and taking it as two steps

`oversell.py`

```text
stock after two sales of the last mouse: -1 <- negative: sold something we do not have
The check and the taking must happen together, and all-or-nothing, as Catalog.reserve does.
```

Both customers saw one mouse and both took it, so the stock went to -1. `Catalog.reserve` checks **every** item first and only then takes them, and an order that cannot be filled takes nothing.

## Looking the price up later

`price_changes.py`

```text
total when the order was placed: 4000
total of the same order later  : 5000 <- the customer is asked for a different amount
with the price copied in       : 5000 <- the order keeps its price
```

An order that stores only the SKU asks the catalog for the price every time, so a price change alters orders that already exist. A `Line` **copies** the name and price when the order is placed.

## A status that is a plain string

`status_as_text.py`

```text
status is now: delivered <- an unpaid order is 'delivered'
With an Enum and a table of allowed moves, a typo is an AttributeError and a skipped step is refused.
```

Any text is accepted, including typos and impossible jumps. A `Status` Enum plus the `ALLOWED` table makes a typo an error and refuses to skip steps.

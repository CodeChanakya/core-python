# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 float_equality.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Comparing floats with ==

`float_equality.py`

```text
The bill is not 0.30. It is 0.30000000000000004
```

`0.1` and `0.2` have no exact binary form, so their sum is a hair away from `0.3`. Never compare floats with `==`. Compare with a tolerance (`abs(a - b) < 1e-9`), or avoid floats for money entirely.

## A Decimal built from a float

`decimal_from_float.py`

```text
From text : 0.1
From float: 0.1000000000000000055511151231257827021181583404541015625
```

The float `0.1` is already wrong before `Decimal` sees it. `Decimal` faithfully copies the wrong value. Always build a `Decimal` from *text*: `Decimal("0.1")`.

## Dividing money and losing the remainder

`lost_paisa.py`

```text
each pays 33333 paise
together   99999 paise
missing    1 paise
```

Three shares of `333_33` paise add up to one paisa less than the bill. Where did it go? `//` threw away the remainder. `split_bill` uses `divmod`, which keeps it, and gives it to the first people.

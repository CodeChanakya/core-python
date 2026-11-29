# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_argument.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A required argument was left out

`missing_argument.py`

```text
Traceback (most recent call last):
  File "missing_argument.py", line 4, in <module>
    print(gst_amount(1000))
TypeError: gst_amount() missing 1 required positional argument: 'rate'
```

A parameter without a default must be given a value. Either pass it, or give the parameter a default: `def gst_amount(price, rate=18)`.

## A list as a default value

`mutable_default.py`

```text
['pen']
['pen', 'book']
```

The default `[]` is created **once**, when `def` runs, and then shared by every call that does not pass its own. The second bill already holds the first item. No error is raised. Use `bill=None` and create the list inside, as `tax.add_to_bill` does.

## The function never returns the answer

`forgot_return.py`

```text
Amount: None
Traceback (most recent call last):
  File "forgot_return.py", line 6, in <module>
    print("Double:", amount * 2)
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
```

Without `return`, a function gives back `None`. The calculation ran and was thrown away. Later, using that `None` in arithmetic is what fails, far from the real mistake.

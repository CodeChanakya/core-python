# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 use_before_assign.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Using a name before it has a value

`use_before_assign.py`

```text
Traceback (most recent call last):
  File "use_before_assign.py", line 1, in <module>
    print(f"Net pay: {net}")
NameError: name 'net' is not defined. Did you mean: 'next'?
```

A name exists only after the line that assigns it has run. Python reads top to bottom, so using `net` on line 1 fails even though line 2 would have created it.

## A constant that was changed

`constant_changed.py`

```text
Tax on 1000: 100
Tax on 1000: 1000
```

Python has no `final` or `const`. The capital letters are a promise between programmers, and a promise can be broken. A tool such as a linter can warn about it, and good tests catch the result.

## Two names, one object

`name_is_not_a_copy.py`

```text
price      : 80
discounted : 100
basket : ['pen', 'ink']
backup : ['pen', 'ink']
```

For a number, re-pointing `price` leaves `discounted` alone. For a list, `backup = basket` makes a second name for the *same* list, so changing one changes both. This is the most useful thing to understand about names. Program 13 shows how to make a real copy.

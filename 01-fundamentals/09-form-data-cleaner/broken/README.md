# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 bool_of_text.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## bool() of a word

`bool_of_text.py`

```text
bool('False') is True, so this line runs.
Subscribed? True
```

Every non-empty string is true, so `bool("False")` and `bool("no")` are both `True`. Only the empty string is false. Decide for yourself which words mean yes, as `to_bool` does.

## int() of a decimal text

`int_of_fraction.py`

```text
float: 3.5
Traceback (most recent call last):
  File "int_of_fraction.py", line 3, in <module>
    print("int  :", int(text))
ValueError: invalid literal for int() with base 10: '3.5'
```

`int("3.5")` is refused rather than cut, because the text is not a whole number. Convert in two steps if you want it cut: `int(float("3.5"))`. Note `int(3.99)` on a *float* cuts to 3, it does not round.

## Text plus a number

`text_is_not_a_number.py`

```text
Traceback (most recent call last):
  File "text_is_not_a_number.py", line 2, in <module>
    next_year = age_text + 1
TypeError: can only concatenate str (not "int") to str
```

Input is always text. Convert before you calculate: `int(age_text) + 1`. Python will not guess for you, which is a feature: `"29" + 1` could mean `30` or `"291"`.

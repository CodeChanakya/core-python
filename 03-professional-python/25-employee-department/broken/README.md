# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 misspelt_attribute.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## An attribute that was never set

`misspelt_attribute.py`

```text
Asha
Traceback (most recent call last):
  File "misspelt_attribute.py", line 8, in <module>
    print(asha.salry)
AttributeError: 'Employee' object has no attribute 'salry'. Did you mean: 'salary'?
```

Python creates attributes when you assign them and fails when you read one that does not exist. A typo creates no new attribute on a read; it just fails. Newer Python versions even suggest the name you probably meant.

## Two lists, one employee

`same_object_two_places.py`

```text
Engineering sees: 95000
Project team sees: 95000
One object or two? True
```

Putting an object in two lists puts **the same object** in both. A change made through one list shows up through the other. Often that is what you want (a person in a department and on a project). When it is not, make a copy on purpose.

## A list as a default parameter

`mutable_default_in_init.py`

```text
Sales: ['Dev']
HR   : ['Dev']
```

The same trap as Program 18, now in `__init__`: the default list is created once and shared by every department. That is why `Department` takes `employees=None` and builds its own list.

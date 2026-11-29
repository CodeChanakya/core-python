# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_self.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A method without `self`

`missing_self.py`

```text
Traceback (most recent call last):
  File "missing_self.py", line 9, in <module>
    account.deposit(50)
TypeError: Account.deposit() takes 1 positional argument but 2 were given
```

Python passes the object as the first argument of every method call, so `account.deposit(50)` is really `Account.deposit(account, 50)`. Without a `self` parameter, the call has one argument too many. (The count in the message includes `self`.)

## A list on the class is shared by every object

`shared_class_list.py`

```text
Asha's history : [500]
Bilal's history: [500]
```

A name defined directly in the class body belongs to the class, and every instance reads the same one. Bilal sees Asha's deposits, and no error is raised. Create per-object lists in `__init__`: `self.history = []`.

## Writing to a read-only property

`property_without_setter.py`

```text
100
Traceback (most recent call last):
  File "property_without_setter.py", line 11, in <module>
    account.balance = 1_000_000
AttributeError: property 'balance' of 'Account' object has no setter
```

A `@property` with no setter can be read but not assigned. That is exactly how the account protects its balance: changes must go through `deposit` and `withdraw`, which check the rules.

# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 forgot_super_init.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The parent's setup never ran

`forgot_super_init.py`

```text
Doors: 4
Traceback (most recent call last):
  File "forgot_super_init.py", line 12, in <module>
    print("Brand:", car.brand)
AttributeError: 'Car' object has no attribute 'brand'
```

A child that defines its own `__init__` replaces the parent's, it does not add to it. Call `super().__init__(...)` first, or the parent's attributes (`brand` here) are never created.

## `super` without `()`

`super_without_brackets.py`

```text
Traceback (most recent call last):
  File "super_without_brackets.py", line 10, in <module>
    Car("Maruti", 4)
  File "super_without_brackets.py", line 7, in __init__
    super.__init__(brand)
TypeError: descriptor '__init__' requires a 'super' object but received a 'str'
```

`super` on its own is just the class that makes super-objects. You need the call, `super()`, to get the helper that finds the parent.

## An override that asks for more than the parent

`changed_signature.py`

```text
3000
Traceback (most recent call last):
  File "changed_signature.py", line 11, in <module>
    print(vehicle.rental_cost(3))
TypeError: Truck.rental_cost() missing 1 required positional argument: 'tons'
```

Code that works with any `Vehicle` calls `rental_cost(days)`. A child that demands an extra argument breaks that promise, and the failure only appears when the loop reaches the child. Keep the same parameters, or give new ones a default.

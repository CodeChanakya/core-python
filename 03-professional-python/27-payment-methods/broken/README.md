# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 instantiate_abstract.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Creating an abstract class

`instantiate_abstract.py`

```text
Traceback (most recent call last):
  File "instantiate_abstract.py", line 8, in <module>
    method = PaymentMethod()
TypeError: Can't instantiate abstract class PaymentMethod without an implementation for abstract method 'charge'
```

An abstract class is a contract, not a thing. Python refuses to create one while any abstract method is unimplemented. Create one of its subclasses instead.

## A subclass that keeps a promise only half way

`incomplete_subclass.py`

```text
Traceback (most recent call last):
  File "incomplete_subclass.py", line 16, in <module>
    wallet = Wallet()
TypeError: Can't instantiate abstract class Wallet without an implementation for abstract method 'refund'
```

A subclass must implement **every** abstract method before it can be created. The error names the ones that are missing, and it appears when you create the object, not later in the middle of a checkout.

## The decorator without `ABC`

`forgot_abc_base.py`

```text
Created with no complaint: <__main__.PaymentMethod object at 0x7f2309ebaf90>
charge() gives back: None
```

`@abstractmethod` only has power inside a class that inherits from `ABC`. Without it nothing is enforced: the object is created, and `charge()` quietly returns `None`.

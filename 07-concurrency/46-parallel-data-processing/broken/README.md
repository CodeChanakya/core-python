# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 lambda_not_picklable.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Sending a lambda to a process

`lambda_not_picklable.py`

```text
a named function  : [2, 4, 6]
a lambda          : could not be pickled, so it could not be sent to the child
```

Everything sent to a child is pickled, and a pickle of a function is just its **name**, found again in the child. A lambda has no importable name, so it cannot be sent. Use a normal top-level `def`.

## Expecting a global to be shared

`memory_not_shared.py`

```text
inside the child, the list grows: [1, 2, 3]
in the parent, the list is still : []
Each process has its own memory. Send results back with return, a Queue or a shared Value.
```

Each process has its own memory. The child appended to its own copy of `results`, and the parent's list is untouched. Pass data back with `return`, a `Queue`, or a shared `Value` with a lock.

## No `if __name__ == "__main__":`

`no_main_guard.py`

```text
a child crashed with RuntimeError: True
Python explains the cause      : True
Every spawned child re-imports the file. Without the guard, each child would start more children.
```

With `spawn`, every child starts by importing the main file. Without the guard it would start its own children, and so on. Python stops this with a `RuntimeError`. The fix is to put the starting code under the guard.

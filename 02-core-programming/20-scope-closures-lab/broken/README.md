# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 unbound_local.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Reassigning a global without `global`

`unbound_local.py`

```text
Traceback (most recent call last):
  File "unbound_local.py", line 7, in <module>
    print(count_visit())
  File "unbound_local.py", line 4, in count_visit
    visits += 1
UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value
```

Because the function assigns to `visits`, Python decides `visits` is a local name for the whole function, so reading it before the assignment fails. Declare `global visits` (or better, pass the value in and return the new one).

## Using a local name outside its function

`name_outside_function.py`

```text
1180.0
Traceback (most recent call last):
  File "name_outside_function.py", line 6, in <module>
    print("GST was", gst)
NameError: name 'gst' is not defined
```

`gst` exists only while `total_with_gst` runs. Return the values you need from the function instead.

## Every lambda sees the last value

`loop_trap.py`

```text
You pressed Close
You pressed Close
You pressed Close
```

The lambda looks up `label` when it is **called**, not when it is created. By then the loop has finished and `label` is `"Close"`. No error is raised. Fix it with `lambda label=label: ...`.

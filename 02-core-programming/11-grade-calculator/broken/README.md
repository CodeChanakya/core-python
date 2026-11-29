# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 order_of_checks.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Checks in the wrong order

`order_of_checks.py`

```text
95 -> D
80 -> D
65 -> D
45 -> D
10 -> F
```

The first true condition wins, and `95 >= 40` is true, so everyone with 40 or more gets a D. Put the strictest check first, or use ranges that cannot overlap. No error is raised: the program is simply wrong, and only a test would notice.

## `=` where `==` was meant

`equals_in_condition.py`

```text
  File "equals_in_condition.py", line 2
    if attendance = 80:
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

Python refuses to treat an assignment as a question. The message even suggests the fix.

## `or` where `and` was meant

`or_instead_of_and.py`

```text
Passed
But attendance was only 50
```

With `or`, one good number is enough, so 90 marks and 50% attendance passes. This also raises no error. Say the rule aloud ("marks enough *and* attendance enough") and then write the word you said.

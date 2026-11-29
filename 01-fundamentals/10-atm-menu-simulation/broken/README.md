# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 input_is_text.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## input() always returns text

`input_is_text.py`

```text
Amount: Double: 55
Traceback (most recent call last):
  File "input_is_text.py", line 3, in <module>
    print("Plus 100:", amount + 100)
TypeError: can only concatenate str (not "int") to str
```

Type `5` and `amount * 2` is `"55"`, because `*` repeats text, and `amount + 100` is an error. Convert straight away: `amount = int(input(...))`. The run below was given the line `5`.

## A loop that never ends

`forever.py`

```text
Turn 1 balance 1000
Turn 2 balance 1000
Turn 3 balance 1000
Turn 4 balance 1000
Turn 5 balance 1000
(stopping here: a real program would run for ever)
```

The condition `balance > 0` is never changed inside the loop, so it stays true. Every `while` needs something in its body that moves it towards false. This file stops itself after five turns so that you can run it safely. If a real program hangs, press Ctrl+C.

## Input that never comes

`input_ends.py`

```text
Your name: Traceback (most recent call last):
  File "input_ends.py", line 1, in <module>
    name = input("Your name: ")
EOFError: EOF when reading a line
```

When the input is empty, because a file ended or the user pressed Ctrl+D, `input()` raises `EOFError`. The ATM catches it and says goodbye. A script without that catch stops with a traceback. The run below was given no input at all.

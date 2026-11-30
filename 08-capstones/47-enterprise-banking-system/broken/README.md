# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 float_money.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Money in a float

`float_money.py`

```text
ten deposits of 0.10 give   : 0.9999999999999999
is that exactly 1.00?       : False
the same, in whole cents    : 100 -> True
A float cannot hold 0.10 exactly. Keep cents in an int, and parse text with Decimal.
```

Ten deposits of `0.10` do not add up to exactly `1.00`, because `0.10` has no exact binary form. The bank keeps **whole cents** in an `int` and parses text with `Decimal`.

## SQL built with an f-string

`sql_fstring.py`

```text
built with an f-string : ['Asha', 'Ravi', 'Meera'] <- every account leaked
built with a ? mark    : [] <- the text is only ever data
```

The attacker's text became part of the SQL, so the `OR '1'='1'` made the condition always true and every row came back. With a `?` placeholder the text is only ever data, never SQL.

## A transfer without a transaction

`no_transaction.py`

```text
money in the bank before: 10000
the transfer failed     : power cut
money in the bank after : 6000 <- 40.00 has vanished
```

Each statement committed on its own, so the debit stayed after the crash and the credit never happened: money vanished. Inside `with conn:` the debit would have been rolled back.

# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 sql_injection.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Building SQL with an f-string

`sql_injection.py`

```text
string building : [('alice', 'a-secret'), ('bob', 'b-secret')]
with a ? marker : []
```

Pasting text into the SQL lets the text change the question: `nobody' OR '1'='1` made the condition true for every row, so both secrets leaked. A `?` marker sends the value separately from the SQL, so it can only ever be a value.

## Closing without committing

`forgot_commit.py`

```text
notes saved after reopening: 0
```

Inserts happen inside a transaction that only `commit()` makes permanent. Closing first throws the change away, so the note is gone when the file is reopened. `with conn:` commits for you.

## Expecting `with conn:` to close the connection

`with_does_not_close.py`

```text
after the with block, the connection still works: 1
after close(): ProgrammingError
```

For a database connection, `with` means "commit or roll back", not "close". The connection stays open afterwards. `ContactBook` closes its connection itself in `__exit__`.

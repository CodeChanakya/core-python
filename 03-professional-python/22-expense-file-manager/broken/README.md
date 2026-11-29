# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 file_not_found.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The file is not there

`file_not_found.py`

```text
Traceback (most recent call last):
  File "file_not_found.py", line 1, in <module>
    with open("expenses.csv") as file:
FileNotFoundError: [Errno 2] No such file or directory: 'expenses.csv'
```

Python looks in the **current folder** (where you ran the command), not where the script lives. Check the spelling and the folder, or catch `FileNotFoundError` and decide what a missing file should mean, as `read_or_empty` does.

## Writing to a file opened for reading

`write_in_read_mode.py`

```text
Traceback (most recent call last):
  File "write_in_read_mode.py", line 8, in <module>
    file.write("second line\n")
io.UnsupportedOperation: not writable
```

`open(path)` with no mode is read-only. Use `"w"` to replace the content, `"a"` to add to the end. Be careful with `"w"`: it empties an existing file the moment it opens.

## Reading the file a second time gives nothing

`read_twice.py`

```text
Lines: 3
Content the second time: ''
```

A file object keeps a position. After one full read the position is at the end, so the next read finds nothing, and no error is raised. Read once and keep the result, or call `file.seek(0)` to go back to the start.

# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 no_match_is_none.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Using the result of a search that found nothing

`no_match_is_none.py`

```text
search result: None
Traceback (most recent call last):
  File "no_match_is_none.py", line 6, in <module>
    print(found.group())
AttributeError: 'NoneType' object has no attribute 'group'
```

`re.search` returns `None` when nothing fits, and `None` has no `.group()`. Always check the result first: `if found:`.

## A greedy pattern

`greedy_match.py`

```text
greedy : ['<b>bold</b> and <i>italic</i>']
lazy   : ['<b>', '</b>', '<i>', '</i>']
The greedy pattern swallowed everything between the first < and the last >.
```

`.*` takes as much as it can, so `<.*>` runs from the first `<` to the last `>`. Add `?` (`.*?`) to take as little as possible.

## A dot that was meant literally

`unescaped_dot.py`

```text
pattern 10.0.0.7 matches '10x0y0z7' : True
pattern 10\.0\.0\.7 matches '10x0y0z7' : False
An unescaped dot means any character, not only a dot.
```

In a pattern, `.` means "any character". To match a real dot, write `\.` or use `re.escape`. This is why `valid_ip` and `literal` exist.

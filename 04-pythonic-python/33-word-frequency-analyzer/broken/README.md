# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_key.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Adding to a key that does not exist yet

`missing_key.py`

```text
Traceback (most recent call last):
  File "missing_key.py", line 3, in <module>
    counts[word] += 1
KeyError: 'a'
```

A plain dictionary has no entry for a new word, so `counts[word] += 1` fails with `KeyError`. `Counter` or `defaultdict(int)` start every key at zero.

## `groupby` on unsorted data

`groupby_unsorted.py`

```text
2 ['bb']
1 ['a']
2 ['cc']
1 ['b']
Expected two groups (lengths 1 and 2), but there are four.
```

`groupby` only joins neighbours with the same key. Without sorting, the same length appears in several groups. Sort by the same key first.

## Using an iterator twice

`used_up_iterator.py`

```text
first pass : [('a', 'b'), ('b', 'c'), ('c', 'd')]
second pass: []
The iterator was used up by the first pass.
```

Tools such as `pairwise` return an iterator, which can be read only once. Turn it into a list if you need it again.

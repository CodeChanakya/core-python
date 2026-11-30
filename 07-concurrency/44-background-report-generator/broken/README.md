# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 race_condition.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Two threads, one counter

`race_condition.py`

```text
two increments, expected 2, got 1
Without the barrier this happens only now and then, which is what makes it so hard to find.
```

`value = current + 1` is a read, an add and a write. If both threads read before either writes, one update is lost. Here a `Barrier` forces the overlap so it happens every time; in a real program it happens now and then. A `Lock` around the three steps fixes it.

## A deadlock

`deadlock_timeout.py`

```text
thread 1 could not get lock_b: deadlock
thread 2 could not get lock_a: deadlock
Each one holds what the other needs. The fix: every thread takes the locks in the same order.
```

Thread 1 holds `lock_a` and wants `lock_b`; thread 2 holds `lock_b` and wants `lock_a`. Neither can ever continue. The demo gives up after 0.3 seconds so it can report; a real deadlock waits forever. Take locks in one agreed order, or hold only one at a time.

## An error nobody sees

`exception_swallowed.py`

```text
task submitted, and nothing was printed: the error is stored in the future
the program carried on as if all was well
future.exception(): ValueError('boom')
future.result() raises it: boom
```

An exception inside a pool task is stored in its `Future`. If you never call `result()` or `exception()`, the program carries on as if nothing happened. Always collect the results.

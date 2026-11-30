# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 forgot_await.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Calling a coroutine without await

`forgot_await.py`

```text
result is a coroutine and not the string 'hello'
Python warns: RuntimeWarning - coroutine 'greet' was never awaited
with await: hello
```

`greet()` does not run the function. It returns a coroutine object, and the code inside never executes. Python warns "was never awaited" when the object is thrown away. Always `await` it, or wrap it in a task.

## A blocking call inside async code

`blocking_sleep.py`

```text
time.sleep(0.2)            heartbeat ticked while we paused: False
await asyncio.sleep(0.2)   heartbeat ticked while we paused: True
One blocking call in async code freezes every other task, however many there are.
```

`time.sleep` blocks the whole thread, and an event loop has only one. Every other task stops until it returns. Use `await asyncio.sleep`, and for slow blocking calls use `await asyncio.to_thread(...)`.

## Errors from a TaskGroup arrive in a group

`exception_group.py`

```text
plain `except ValueError` did NOT catch it. What arrived: ExceptionGroup
`except* ValueError` caught: ['boom']
```

`TaskGroup` can have several tasks fail at once, so it raises an `ExceptionGroup`, and a plain `except ValueError` does not match it. Use `except* ValueError`, which handles each matching error inside the group.

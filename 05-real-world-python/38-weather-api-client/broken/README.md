# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 connection_refused.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Calling a server that is not running

`connection_refused.py`

```text
Error type : URLError
Reason type: ConnectionRefusedError
Nobody was listening, so the connection was refused.
```

When nothing listens at the address, the operating system refuses the connection. `urllib` wraps that as `URLError`, with the real cause in `error.reason`. A client must expect this and report it clearly.

## Expecting a 404 as a normal reply

`http_error_is_an_exception.py`

```text
urlopen did not return a response. It raised HTTPError with code 404
```

With `urllib`, a 4xx or 5xx status does not come back as a response. It is raised as `HTTPError`, which has the status in `.code` and the body to read. Catch it and decide: retry (5xx) or give up (4xx).

## Pasting text into a URL

`unencoded_query.py`

```text
InvalidURL: URL can't contain control characters. '/weather?city=New York' (found at least ' ')
Spaces and accents must be encoded first: urllib.parse.urlencode({'city': city}) gives city=New+York
```

A space (or an accent) cannot appear in a URL as it is. `urlencode` turns `New York` into `New+York` and `ã` into `%C3%A3`, so the server sees what you meant.

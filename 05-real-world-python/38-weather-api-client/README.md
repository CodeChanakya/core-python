# 38 · Weather API Client

**Phase 05 · Real-World Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: HTTP requests and replies, status codes, `urllib.request` and `urllib.parse`, query strings and URL encoding, reading and sending JSON, timeouts, retries with back-off, a client that turns network trouble into its own clear errors, and a fake server started inside the program with `http.server` and a thread.

---

## The problem

Most real programs talk to another program over the network: a payment service, a weather service, a database in another building. The conversation is **HTTP**: your program sends a request (a method, an address, some headers, maybe a body), and the server sends back a status code and a body. Things go wrong in ways a local function never does: the server is down, slow, busy, or returns nonsense.

The Weather API Client asks a weather service for the temperature in a city. To keep every run identical, and to keep the lesson free of accounts, keys and internet access, the "service" is a small server the program starts on your own machine (`127.0.0.1`) in a background thread. The client encodes the request, sets a timeout, retries a busy server with growing delays, never retries a request that cannot succeed, and turns every failure into one of its own named errors.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-38.svg"><img alt="Flow of Program 38, Weather API Client, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-38.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A courier who delivers a question to an office: the address is written carefully, the courier waits only so long at the door, tries again if the office says "busy", and comes back with a clear note if the office is closed. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | urllib.request raises HTTPError for 4xx and 5xx, URLError for connection failures, and may raise TimeoutError directly while reading. Retrying is safe for idempotent methods such as GET, not for POST. Back-off with an injectable sleep makes the timing testable. ThreadingHTTPServer on port 0 gives a real HTTP peer with no fixed port, so tests exercise real sockets and still run offline. |

<details>
<summary>Text version of the flow</summary>

1. **A city name** (input): Trimmed, checked for empty text, then encoded into a query string. (`weather_client.py`)
2. **Send the request** (work): urllib sends a GET with a User-Agent and a timeout to 127.0.0.1. (`weather_client.py`)
3. **Look at the status** (check): 2xx is good, 4xx is our mistake (no retry), 5xx and timeouts are retried with growing pauses. (`weather_client.py`)
4. **Parse the reply** (store): JSON text becomes a Weather object, or BadResponse if it is not what was promised. (`weather_client.py`)
5. **A result or a named error** (result): CityNotFound, ServiceUnavailable or BadResponse: one family, easy to catch. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Starts the fake server, then makes good calls, bad calls, retries and a timeout. |
| 2 | [`src/weather_client.py`](src/weather_client.py) | The client. Read `_request` carefully: it is where the retries and the error mapping live. |
| 3 | [`src/fake_server.py`](src/fake_server.py) | The server. It is plain `http.server` and shows what the other side of an HTTP call looks like. |
| 4 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 5 | [`tests/test_weather_client.py`](tests/test_weather_client.py) | Every test talks to a real (local) server, so redirects, encoding and failures are real, not imagined. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. A normal call
   Paris: 14.5°C (58.1°F), cloudy
   the server saw: ('GET', '/weather?city=Paris') | User-Agent: CodeChanakya-WeatherClient/1.0

2. Awkward but valid input
   Oslo: -3.0°C (26.6°F), snow
   São Paulo: 27.5°C (81.5°F), sunny
   London: 11.0°C (51.8°F), rain
   'São Paulo' travelled as: /weather?city=S%C3%A3o+Paulo

3. Calls that cannot succeed (never retried)
   unknown city            -> CityNotFound: Atlantis
   empty city              -> ValueError: city is required
   reply that is not JSON  -> BadResponse: the reply is not JSON
   missing page            -> BadResponse: unexpected status 404
   HTTP calls made for those four: 3 (the empty city never left the program)

4. A busy server (503) is retried with growing pauses
   Paris: 14.5°C (58.1°F), cloudy | attempts: 3 | pauses: [0.1, 0.2]
   server stays busy       -> ServiceUnavailable: no good answer from the service after 3 attempt(s)
   attempts: 3 | pauses: [0.1, 0.2]

5. Posting is not retried
   alert ids: 1 2
   busy server, POST       -> ServiceUnavailable: no good answer from the service after 1 attempt(s)
   attempts: 1 | pauses: [] | alerts stored: [('Oslo', 'ice on roads'), ('Paris', 'storm')]
   empty message           -> BadResponse: the server refused the alert: message is required

6. A server that is too slow
   timeout 0.2 s, 1 retry  -> ServiceUnavailable: no good answer from the service after 2 attempt(s)
   pauses: [0.1]

7. After the server has stopped
   connection refused      -> ServiceUnavailable: no good answer from the service after 1 attempt(s)

8. Reading a reply needs no network at all
   Rome: 20.0°C (68.0°F), sunny
   not JSON                -> BadResponse: the reply is not JSON
   a list                  -> BadResponse: the reply is not a JSON object
   missing key             -> BadResponse: the reply is missing city, temp_c or conditions
   text for a number       -> BadResponse: the reply is missing city, temp_c or conditions
```

## What happens when you run it

1. `FakeWeatherServer` is a context manager (Program 31). Entering it builds an `http.server.ThreadingHTTPServer` on `127.0.0.1`, port `0`. Port 0 means "choose any free port", so two programs never fight over one. A **thread** runs `serve_forever()`, so the server answers requests while the main program carries on.
2. `WeatherClient.get_weather("Paris")` trims the text, then builds `/weather?city=Paris` using `urlencode`. For `São Paulo` that gives `city=S%C3%A3o+Paulo`, which the server decodes back.
3. `_request` builds a `urllib.request.Request` with a `User-Agent` header and sends it with a **timeout**. Without a timeout, a silent server would make the program wait forever.
4. The reply is decided by its **status code**:
   - **2xx** means success. The body is returned.
   - **4xx** means the request was wrong (a missing city is 400, an unknown one is 404). Asking again gives the same answer, so there is no retry.
   - **5xx** means the server had a problem (here 503, "busy"). A GET is tried again after 0.1 s, then 0.2 s, and so on, doubling.
5. `urlopen` raises `HTTPError` for 4xx and 5xx. The client catches it, reads the body with `error.read()`, and closes it with `with error:`.
6. Network problems (`URLError`, `TimeoutError`, `ConnectionError`) are also retried. After the last attempt the client raises `ServiceUnavailable`, so the caller sees one named error, not a pile of lower-level ones.
7. A **POST** is sent only once. If the first try reached the server but the reply was lost, a second try could create the alert twice.
8. `sleep` is a constructor argument. `main.py` and the tests pass `pauses.append` instead of `time.sleep`, so the retry tests run instantly and still check the pauses `[0.1, 0.2]`.

## Reading an HTTP status

| Range | Meaning | What the client does |
|---|---|---|
| 200 to 299 | It worked | Return the body |
| 400 to 499 | Your request was wrong | Raise a clear error, never retry |
| 500 to 599 | The server had trouble | Retry a GET after a pause |
| No reply at all | Server down or too slow | Retry a GET after a pause |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `urllib.request.Request(url, data, headers, method)` | Describes one request without sending it. |
| `opener.open(request, timeout=2)` | Send it. Gives a response, or raises. |
| `with ... as response:` | Close the connection when done. |
| `response.status` / `.read()` | The status code, and the body as bytes. |
| `.decode("utf-8")` | Turn the bytes into text. |
| `HTTPError` | A reply with a 4xx or 5xx status. It has `.code` and a body. |
| `URLError` | The request never got a reply (`.reason` says why). |
| `urllib.parse.urlencode(dict)` | Build `a=1&b=x+y` with everything encoded. |
| `ProxyHandler({})` | "Do not use any proxy". Without it, a proxy setting in the environment could take over a local call. |
| `http.server.ThreadingHTTPServer` | A server that handles each request in its own thread. |
| `BaseHTTPRequestHandler` | Your class with `do_GET` and `do_POST` methods. |
| `send_response`, `send_header`, `end_headers` | Write the status line and headers of a reply. |
| `self.wfile.write(bytes)` | Write the body. |
| `threading.Thread(target=..., daemon=True)` | Run a function in the background; a daemon thread never keeps the program alive. |
| `threading.Event` | A flag one thread can wait on and another can set. |
| `server.shutdown()` / `server_close()` | Stop the loop / give the port back. |
| `Retry-After` | A header telling the client how long to wait. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `timeout=` | A slow server blocks the program until the operating system gives up. |
| Retry 4xx replies too | The client asks "Atlantis" three times and always gets the same 404. |
| Retry POST | A 503 after a successful write could create duplicate alerts. |
| Remove `proxies={}` in `main.py` | On a computer with a proxy setting, the call to `127.0.0.1` may be sent to the proxy and fail. |
| Replace `urlencode` with an f-string | `São Paulo` and `A&B` break the URL. |

## Common mistakes

| Mistake | What you see |
|---|---|
| No timeout | The program hangs when the server is slow |
| Expecting a 404 as a return value | `HTTPError` is raised instead |
| Retrying everything | Duplicates, and delays that cannot help |
| Pasting text into a URL | `InvalidURL: URL can't contain control characters` |
| Hard-coding a port in tests | Fails when the port is already in use |
| Real sleeping in retry tests | Slow tests; inject `sleep` instead |
| Calling a real service from tests | Tests fail when the network or the service does |

## Tests

30 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ParseTest` | Reading replies without any network, bad replies, temperature conversion and the error family. |
| `GoodCallTest` | A known city, case and spaces, accents and symbols encoded, the User-Agent header and a trailing slash. |
| `ErrorTest` | Unknown city, blank city never sent, 4xx never retried, text that is not JSON and unknown pages. |
| `RetryTest` | Busy then success, giving up, no retries, doubling pauses, POST never retried, timeout and connection refused. |
| `PostTest` | Alert ids, a refused alert with the server's reason, and bad bodies answered with 400. |
| `ServerTest` | The server stops cleanly, each gets its own port and requests are recorded in order. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (30 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 39, the Command-Line Task Tracker, builds a real command-line tool with `argparse` and `logging`.

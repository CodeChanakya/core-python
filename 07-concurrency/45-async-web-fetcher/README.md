# 45 · Async Web Fetcher

**Phase 07 · Concurrency** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `async def` and `await`, `asyncio.run`, coroutines versus tasks, `asyncio.TaskGroup`, `asyncio.gather`, `asyncio.timeout`, `asyncio.Semaphore`, cancellation, `ExceptionGroup` and `except*`, why a blocking call freezes everything, and a small HTTP client and server written with `asyncio` streams.

---

## The problem

Fetching a web page is mostly **waiting**: for the network to answer. A program that fetches fifty pages one after another waits fifty times in a row. With `asyncio`, one thread starts a request, and while it waits, starts the next, and the next. When an answer arrives, the program carries on with that page. One thread can have hundreds of requests waiting at once, with none of the locks of Program 44, because only one piece of code ever runs at a time, and it changes over only at an `await`.

This program is a small page fetcher and crawler. To stay fast, free and repeatable it talks to a **tiny web server written in the same program** (`asyncio.start_server` on your own machine), whose answers are controlled by events and not by clocks. The fetcher itself is a real HTTP client built on `asyncio.open_connection`. It limits how many requests run at once, gives up on a page that never answers, reports errors per page, races two requests and cancels the loser, and crawls a small site breadth-first.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-45.svg"><img alt="Flow of Program 45, Async Web Fetcher, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-45.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A waiter with ten tables. He takes one order, hands it to the kitchen, and while the food cooks goes to the next table. He never stands still waiting at one table, and he is still only one person. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | asyncio runs coroutines on one thread in an event loop. A coroutine runs until it awaits something that is not ready, and the loop then runs another. Tasks wrap coroutines so they run concurrently; TaskGroup waits for all of them and cancels the rest if one fails, raising an ExceptionGroup. Cancellation is delivered as CancelledError at an await, so cleanup belongs in finally. Blocking calls stall the whole loop and must be moved to a thread with asyncio.to_thread. Control tests with Events, never real delays. |

<details>
<summary>Text version of the flow</summary>

1. **A list of paths** (input): The pages to fetch, a limit and a timeout. (`src/fetcher/fetching.py`)
2. **Start every fetch** (work): Each fetch is a task. At an await, the loop switches to another task. (`src/fetcher/client.py`)
3. **Limit and time out** (check): A Semaphore caps the concurrency, and asyncio.timeout stops a page that never answers. (`src/fetcher/fetching.py`)
4. **Errors as results** (store): A failed page becomes an Outcome, so the rest carry on. (`src/fetcher/fetching.py`)
5. **Results, or a crawl** (result): Outcomes in request order, a race winner, or a list of pages found. (`src/main.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos. The output never depends on how fast the machine is. |
| 2 | [`src/fetcher/client.py`](src/fetcher/client.py) | `fetch`: open a connection, send a request, read the answer, always close. |
| 3 | [`src/fetcher/fetching.py`](src/fetcher/fetching.py) | `fetch_all` with a limit, `fetch_first` that cancels the loser, and `crawl`. |
| 4 | [`src/fetcher/server.py`](src/fetcher/server.py) | The fake web site: pages, pages that wait for each other, and a page that never answers. |
| 5 | [`src/fetcher/parse.py`](src/fetcher/parse.py) | Finding the title and the links in a page with `html.parser`. |
| 6 | [`tests/test_fetching.py`](tests/test_fetching.py) | How to test async code with plain `asyncio.run`, and no plugin. |
| 7 | [`broken/`](broken/) | Forgetting `await`, blocking the loop, and a group of errors that `except` cannot catch. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

From Phase 6 on, the tests use pytest. Install the tools once from the repo root with `python3 -m pip install -r requirements-dev.txt`.

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the pytest tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. A coroutine does nothing until it is awaited
   calling greeting() gives: coroutine
   awaiting it gives      : hello

2. Fetching one page
   status: 200 OK | body starts: <html><head><title>About us</title>...

3. Four pages that each wait for all four to be in flight together
   results, in order      : ['200 OK', '200 OK', '200 OK', '200 OK']
   most in flight at once : 4 (one at a time, this could never finish)
   one at a time          : no answer for /pair within 0.3 seconds
   two together           : [200, 200]

4. At most 2 at a time, for 6 pages
   all fetched            : True
   most in flight at once : 2

5. Failures become results, one per page
   /ok       200 OK
   /missing  404 Not Found
   /hang     no answer for /hang within 0.2 seconds

6. First answer wins, the other fetch is cancelled
   winner   : /fast 200
   cancelled: ['/slow']

7. Crawling the shop, level by level
   page            status        links  title
   /               200 OK            3  Home
   /about          200 OK            2  About us
   /contact        200 OK            1  Contact
   /products       200 OK            3  Products
   /products/desk  200 OK            1  Desk
   /products/lamp  200 OK            1  Lamp
   /products/pen   200 OK            1  Pen
   /team           404 Not Found     0  None

8. A server that is not there
    connection refused
```

## What happens when you run it

1. `asyncio.run(main())` starts an **event loop**, runs `main` on it, and closes the loop at the end. Section 1 shows the first rule: `greeting()` gives you a **coroutine object**, a recipe that has not been cooked. Nothing runs until something **awaits** it.
2. `FakeSite` starts a small web server in the same loop, on a free port of your own machine. It speaks just enough HTTP for the client.
3. `fetch` opens a connection, sends `GET /path`, reads until the server closes, parses the status line and the body, and **always closes the connection** in a `finally`. Every `await` in it is a place where the loop can run something else.
4. `fetch_all` makes one **task** per page inside a `TaskGroup`. A `Semaphore(limit)` makes tasks wait their turn when `limit` fetches are already running. Section 3 proves the concurrency without a clock: four pages answer only once all four requests are in flight at the same moment. If the program fetched one at a time, those pages would never answer.
5. Section 4 uses the same trick with a limit of 2: the server forces two to be in flight, and the semaphore stops a third. The "most in flight" is exactly 2.
6. A page that never answers is cut off by `asyncio.timeout`, which raises `TimeoutError` at the `await` that was waiting. The client turns it into `FetchTimeout`. Errors become `Outcome` values, so one bad page cannot cancel the others.
7. `fetch_first` starts both fetches, waits for the first to finish (`FIRST_COMPLETED`), then **cancels** the other. A cancelled task gets a `CancelledError` at its `await`, which runs its `finally` and closes the connection.
8. `crawl` fetches the start page, reads its links with `html.parser`, and fetches the new ones as the next wave, and so on. A page is never requested twice, outside links are ignored, and a link to a missing page is reported as `404`.

## async, await, task: what each one is

| Piece | Meaning |
|---|---|
| `async def f(): ...` | Defines a coroutine function. Calling it returns a coroutine object and runs nothing. |
| `await x` | Run coroutine or task `x` to the end and give back its result. While it waits, the loop runs others. Only allowed inside `async def`. |
| `asyncio.run(coro)` | Start a loop, run `coro`, close the loop. Call it once, at the top of the program. |
| `asyncio.create_task(coro)` | Start `coro` running at the same time as the code that called this. Returns a `Task`. |
| `asyncio.TaskGroup()` | `async with` block: tasks created in it are all awaited when the block ends. If one fails, the rest are cancelled. |
| `asyncio.gather(a, b)` | Run several and return a list of results in the order given. |
| `asyncio.timeout(s)` | `async with` block: raises `TimeoutError` if the block takes longer than `s` seconds. |
| `asyncio.Semaphore(n)` | At most `n` tasks inside `async with sem:` at once. |
| `asyncio.Event()` | A flag tasks can `await event.wait()` for. |
| `task.cancel()` | Ask the task to stop: it receives `CancelledError` at its next `await`. |
| `asyncio.to_thread(f, x)` | Run a blocking function in a thread, without freezing the loop. |
| `except* ValueError` | Handle a `ValueError` inside an `ExceptionGroup`. |

## Threads or async?

| | Threads (Program 44) | `asyncio` (this program) |
|---|---|---|
| Good for | a few dozen jobs, or code that blocks and cannot change | thousands of connections that mostly wait |
| Switches between jobs | anywhere, at any moment | **only at `await`** |
| Shared data | needs locks | usually safe, because nothing else runs between awaits |
| Cost of one more job | a thread (some memory) | a task (very little) |
| Blocking call | only blocks its own thread | **freezes everything** |

## How to test async code

- Write the scenario as an `async def` and run it with **`asyncio.run`**. No plugin is needed, and each test gets a fresh event loop.
- Never test with real delays. Use `Event`s to say "now", and `site.wait_for_requests(n)` to say "all of them are in flight".
- Put the whole scenario inside `asyncio.timeout(30)`, so a bug fails the test and does not hang the run.
- Check the **maximum** that ever ran together, and make the server force that maximum, so the check cannot pass by luck.

## What changes if you change the code

| Change | What the tests say |
|---|---|
| Remove the `Semaphore` | `test_the_limit_is_never_exceeded` fails (more than `limit` in flight) |
| Fetch one page at a time in a loop | `test_the_requests_really_run_together` fails with a timeout |
| Forget `writer.close()` | Connections stay open and the server cannot shut down cleanly |
| Skip the `finally` in `fetch_first` | The slower fetch keeps running after the winner is found |
| Do not remember visited pages in `crawl` | The crawl never ends on a site whose pages link back to each other |
| Use `time.sleep` in a task | Every other task freezes while it sleeps |

## Common mistakes

| Mistake | What you see |
|---|---|
| Calling an `async def` without `await` | A coroutine object, and a "never awaited" warning |
| `time.sleep` or a blocking library call in a coroutine | Everything stops for that long |
| `asyncio.run` inside a running loop | `RuntimeError: asyncio.run() cannot be called from a running event loop` |
| Awaiting the same coroutine object twice | `RuntimeError: cannot reuse already awaited coroutine` |
| `except ValueError` around a `TaskGroup` | The `ExceptionGroup` goes straight past it |
| Starting a task and keeping no reference | The task can be garbage-collected before it finishes |
| Catching `CancelledError` and carrying on | The task cannot be cancelled and the program will not stop |

## Tests

56 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_parse.py` | Titles, links kept and links left out (other sites, mail, anchors), relative links and fragments. |
| `test_client.py` | Parsing responses, real fetches from the fake server, big and non-English bodies, timeouts and a refused connection. |
| `test_fetching.py` | Order, real concurrency, the limit reached and never passed, errors as results, a race with a cancelled loser, and the crawl. |
| `test_server.py` | The fake server itself: in-flight counting, reset and closing with a page that never answers. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 9 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (56 tests) and `./run.sh --solutions` passes (9 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 46, Parallel Data Processing, uses several processes with `multiprocessing`, which is how Python code uses more than one CPU core.

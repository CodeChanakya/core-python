# Phase 07 · Concurrency

Threads, asyncio and multiprocessing. 3 programs.

| No. | Program | New ideas |
|---|---|---|
| 44 | [Background Report Generator](44-background-report-generator) | Threads, ThreadPoolExecutor |
| 45 | [Async Web Fetcher](45-async-web-fetcher) | asyncio, await |
| 46 | [Parallel Data Processing](46-parallel-data-processing) | multiprocessing |

## Mastery checkpoint

Without looking at a solution, write a tool that processes 200 small text files three ways: one after another, with a thread pool and with a process pool. Show that all three give the same answer, say which one is fastest on your machine and why, and handle one file that raises an error.

Move to Phase 8 when you can explain why threads do not speed up CPU-bound Python, what `await` gives back to the event loop, why a lambda cannot be sent to a process, and what the `__main__` guard is for.

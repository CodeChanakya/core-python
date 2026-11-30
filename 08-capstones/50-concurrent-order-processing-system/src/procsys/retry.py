"""Try again, waiting longer each time. `sleep` can be replaced so tests and demos never really wait."""
import asyncio

from .errors import TemporaryError


def retry_delays(base, attempts):
    """The waits between attempts: retry_delays(0.1, 4) -> [0.1, 0.2, 0.4]. There is no wait after the last attempt."""
    return [base * 2**step for step in range(max(attempts - 1, 0))]


async def retry(operation, *, attempts=3, base_delay=0.1, sleep=asyncio.sleep, retry_on=(TemporaryError,)):
    """Call `await operation()` up to `attempts` times. Returns (value, attempts used). Other errors are not retried.

    Real systems add a little random jitter to each delay; it is left out here so that every run is the same.
    """
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    delays = retry_delays(base_delay, attempts)
    for attempt in range(1, attempts + 1):
        try:
            return await operation(), attempt
        except retry_on as error:
            error.attempts = attempt                   # so the caller can report how many times we tried
            if attempt == attempts:
                raise
            await sleep(delays[attempt - 1])

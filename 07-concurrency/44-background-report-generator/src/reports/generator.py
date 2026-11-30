"""Build many reports on a thread pool and return the results in the order they were asked for."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass

from .report import Report, build_report


@dataclass(frozen=True)
class Result:
    region: str
    report: Report | None
    error: str | None

    @property
    def ok(self):
        return self.error is None


def _attempt(region, build):
    """Runs on a worker thread. An error is turned into data, so one bad region cannot lose the others."""
    try:
        return Result(region, build(region), None)
    except Exception as error:
        return Result(region, None, f"{type(error).__name__}: {error}")


def generate_all(regions, *, workers=4, build=build_report, on_done=None):
    """Results come back in the order of `regions`, however the threads finish.

    `on_done(result, finished, total)` is called as each report completes. It runs on the CALLING thread
    (the one that called generate_all), so it needs no lock of its own.
    """
    regions = list(regions)
    if workers < 1:
        raise ValueError("workers must be at least 1")
    if len(set(regions)) != len(regions):
        raise ValueError("each region may appear only once")
    finished = {}
    with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="report") as pool:
        futures = [pool.submit(_attempt, region, build) for region in regions]
        for future in as_completed(futures):                # in the order they FINISH
            result = future.result()
            finished[result.region] = result
            if on_done is not None:
                on_done(result, len(finished), len(regions))
    return [finished[region] for region in regions]         # back in the order they were ASKED for

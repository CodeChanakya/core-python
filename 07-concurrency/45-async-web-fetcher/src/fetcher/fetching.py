"""Fetching many pages at once, racing two, and crawling a site."""
import asyncio
from dataclasses import dataclass

from .client import FetchError, Response, fetch
from .parse import extract_links, extract_title


@dataclass(frozen=True)
class Outcome:
    path: str
    response: Response | None
    error: str | None

    @property
    def ok(self):
        return self.response is not None and 200 <= self.response.status < 300

    def describe(self):
        if self.response is not None:
            return f"{self.response.status} {self.response.reason}"
        return self.error


async def fetch_all(host, port, paths, *, limit=5, timeout=5.0):
    """Fetch every path, at most `limit` at the same moment. Results are in the order of `paths`.

    A failure becomes an Outcome with an error text, so one bad page cannot cancel the others.
    """
    if limit < 1:
        raise ValueError("limit must be at least 1")
    gate = asyncio.Semaphore(limit)

    async def one(path):
        async with gate:                                   # waits here while `limit` fetches are already running
            try:
                return Outcome(path, await fetch(host, port, path, timeout=timeout), None)
            except FetchError as error:
                return Outcome(path, None, str(error))

    async with asyncio.TaskGroup() as group:               # leaving the block waits for every task
        tasks = [group.create_task(one(path)) for path in paths]
    return [task.result() for task in tasks]


async def fetch_first(host, port, paths, *, timeout=5.0):
    """Start every fetch, return the first to finish, and cancel the rest.

    Returns (path of the winner, its Response, paths that were cancelled).
    """
    tasks = [asyncio.create_task(fetch(host, port, path, timeout=timeout), name=path) for path in paths]
    try:
        done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    finally:
        for task in tasks:
            if not task.done():
                task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)        # let the cancelled ones finish cleaning up
    winner = min(done, key=lambda task: task.get_name())
    return winner.get_name(), winner.result(), sorted(task.get_name() for task in tasks if task.cancelled())


@dataclass(frozen=True)
class Page:
    path: str
    status: str
    title: str | None
    links: int


async def crawl(host, port, start="/", *, limit=3, max_pages=20, timeout=5.0):
    """Visit the site breadth-first: the start page, then every page it links to, and so on.
    Each wave is fetched concurrently. Returns the pages sorted by path."""
    seen = {start}
    frontier = [start]
    pages = {}
    while frontier and len(pages) < max_pages:
        batch, frontier = frontier[:max_pages - len(pages)], frontier[max_pages - len(pages):]
        for outcome in await fetch_all(host, port, batch, limit=limit, timeout=timeout):
            title, links = None, []
            if outcome.ok:
                title = extract_title(outcome.response.body)
                links = extract_links(outcome.response.body, outcome.path)
            pages[outcome.path] = Page(outcome.path, outcome.describe(), title, len(links))
            for link in links:
                if link not in seen:
                    seen.add(link)
                    frontier.append(link)
        frontier.sort()
    return [pages[path] for path in sorted(pages)]

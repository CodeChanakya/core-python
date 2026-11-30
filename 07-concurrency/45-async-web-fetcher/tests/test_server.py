import asyncio

from conftest import HOST
from fetcher.client import fetch
from fetcher.server import FakeSite


def test_the_server_counts_what_is_in_flight(run):
    async def scenario(site):
        gate = site.holds["/wait"]
        tasks = [asyncio.create_task(fetch(HOST, site.port, "/wait")) for _ in range(3)]
        await site.wait_for_requests(3)
        busy = site.in_flight
        gate.set()
        await asyncio.gather(*tasks)
        return busy, site.in_flight, site.max_in_flight

    def setup(site):
        site.holds["/wait"] = asyncio.Event()

    assert run({"/wait": (200, "ok")}, scenario, setup=setup) == (3, 0, 3)


def test_reset_stats(run):
    async def scenario(site):
        await fetch(HOST, site.port, "/a")
        site.reset_stats()
        return site.log, site.max_in_flight
    assert run({"/a": (200, "")}, scenario) == ([], 0)


def test_leaving_the_server_does_not_wait_for_a_page_that_never_answers():
    async def go():
        async with FakeSite() as site:
            site.hangs.add("/hang")
            task = asyncio.create_task(fetch(HOST, site.port, "/hang", timeout=30))
            await site.wait_for_requests(1)
        task.cancel()                                  # the server was closed while the request was still waiting
        await asyncio.gather(task, return_exceptions=True)
        return "closed"

    assert asyncio.run(asyncio.wait_for(go(), 10)) == "closed"

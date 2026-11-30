import asyncio

import pytest

from conftest import HOST
from fetcher.fetching import Outcome, Page, crawl, fetch_all, fetch_first
from fetcher.client import FetchTimeout, Response, fetch


def html(title, *links):
    return 200, f"<title>{title}</title>" + "".join(f'<a href="{link}">x</a>' for link in links)


def numbered(count, prefix="/p"):
    return {f"{prefix}/{n}": html(f"Page {n}") for n in range(1, count + 1)}


def test_results_come_back_in_the_order_asked_for(run):
    async def scenario(site):
        return await fetch_all(HOST, site.port, ["/p/3", "/p/1", "/p/2"])
    assert [o.path for o in run(numbered(3), scenario)] == ["/p/3", "/p/1", "/p/2"]


def test_the_requests_really_run_together(run):
    """Four pages answer only when all four are in flight. Sequentially, this could never finish."""
    async def scenario(site):
        outcomes = await fetch_all(HOST, site.port, [f"/p/{n}" for n in range(1, 5)])
        return outcomes, site.max_in_flight

    def setup(site):
        site.meets.update({f"/p/{n}": 4 for n in range(1, 5)})

    outcomes, most = run(numbered(4), scenario, setup=setup)
    assert all(o.ok for o in outcomes)
    assert most == 4


def test_one_at_a_time_would_time_out(run):
    async def scenario(site):
        with pytest.raises(FetchTimeout):
            await fetch(HOST, site.port, "/p/1", timeout=0.3)

    run(numbered(1), scenario, setup=lambda site: site.meets.update({"/p/1": 2}))


@pytest.mark.parametrize("limit", [1, 2, 3])
def test_the_limit_is_never_exceeded(run, limit):
    """Every page holds its answer back. Exactly `limit` requests may reach the server; the others must wait their turn."""
    paths = [f"/p/{n}" for n in range(1, 7)]

    async def scenario(site):
        task = asyncio.create_task(fetch_all(HOST, site.port, paths, limit=limit))
        await site.wait_for_requests(limit)
        await asyncio.sleep(0.1)                          # time for any request that should NOT be sent to arrive
        waiting = site.in_flight
        site.holds["all"].set()
        return waiting, await task, site.max_in_flight

    def setup(site):
        site.holds["all"] = release = asyncio.Event()
        site.holds.update({path: release for path in paths})

    waiting, outcomes, most = run(numbered(6), scenario, setup=setup)
    assert waiting == limit                               # not one more than the limit reached the server
    assert all(o.ok for o in outcomes)
    assert most == limit


def test_failures_are_results_and_the_rest_survive(run):
    async def scenario(site):
        return await fetch_all(HOST, site.port, ["/p/1", "/missing", "/hang"], timeout=0.2)

    outcomes = run(numbered(1), scenario, setup=lambda site: site.hangs.add("/hang"))
    assert [o.describe() for o in outcomes] == ["200 OK", "404 Not Found", "no answer for /hang within 0.2 seconds"]
    assert [o.ok for o in outcomes] == [True, False, False]


def test_no_paths(run):
    async def scenario(site):
        return await fetch_all(HOST, site.port, [])
    assert run({}, scenario) == []


def test_a_bad_limit(run):
    async def scenario(site):
        with pytest.raises(ValueError, match="limit"):
            await fetch_all(HOST, site.port, ["/"], limit=0)
    run({}, scenario)


def test_outcome_describe():
    assert Outcome("/", Response(200, "OK", ""), None).describe() == "200 OK"
    assert Outcome("/", None, "connection refused").describe() == "connection refused"
    assert not Outcome("/", Response(500, "Internal Server Error", ""), None).ok


def test_first_wins_and_the_other_is_cancelled(run):
    async def scenario(site):
        race = asyncio.create_task(fetch_first(HOST, site.port, ["/slow", "/fast"]))
        await site.wait_for_requests(2)
        site.holds["/fast"].set()
        return await race

    def setup(site):
        site.holds.update({"/fast": asyncio.Event(), "/slow": asyncio.Event()})

    pages = {"/fast": html("Fast"), "/slow": html("Slow")}
    winner, response, cancelled = run(pages, scenario, setup=setup)
    assert (winner, response.status, cancelled) == ("/fast", 200, ["/slow"])


def test_the_other_way_round(run):
    async def scenario(site):
        race = asyncio.create_task(fetch_first(HOST, site.port, ["/a", "/b"]))
        await site.wait_for_requests(2)
        site.holds["/a"].set()
        return await race

    def setup(site):
        site.holds.update({"/a": asyncio.Event(), "/b": asyncio.Event()})

    winner, _, cancelled = run({"/a": html("A"), "/b": html("B")}, scenario, setup=setup)
    assert (winner, cancelled) == ("/a", ["/b"])


SHOP = {
    "/": html("Home", "/about", "/products", "/contact"),
    "/about": html("About", "/", "/team"),
    "/products": html("Products", "/products/lamp", "/products/pen"),
    "/products/lamp": html("Lamp", "/products", "../products", "https://elsewhere.example/"),
    "/products/pen": html("Pen", "/products"),
    "/contact": html("Contact", "mailto:a@b.test", "#top"),
}


def test_the_crawl_finds_every_page_once(run):
    async def scenario(site):
        return await crawl(HOST, site.port)

    pages = run(SHOP, scenario)
    assert [p.path for p in pages] == ["/", "/about", "/contact", "/products", "/products/lamp", "/products/pen", "/team"]
    assert pages[0] == Page("/", "200 OK", "Home", 3)
    assert next(p for p in pages if p.path == "/team") == Page("/team", "404 Not Found", None, 0)


def test_each_page_is_requested_exactly_once(run):
    async def scenario(site):
        await crawl(HOST, site.port)
        return sorted(site.log)

    log = run(SHOP, scenario)
    assert log == sorted(set(log))                        # no page twice, even though many pages link to "/products"
    assert len(log) == 7


def test_the_crawl_stops_at_max_pages(run):
    async def scenario(site):
        return await crawl(HOST, site.port, max_pages=3)

    pages = run(SHOP, scenario)
    assert len(pages) == 3
    assert pages[0].path == "/"


def test_a_crawl_that_starts_on_a_missing_page(run):
    async def scenario(site):
        return await crawl(HOST, site.port, "/nowhere")
    assert run({}, scenario) == [Page("/nowhere", "404 Not Found", None, 0)]


def test_a_crawl_with_a_loop_ends(run):
    async def scenario(site):
        return await crawl(HOST, site.port)
    pages = run({"/": html("A", "/b"), "/b": html("B", "/")}, scenario)
    assert [p.path for p in pages] == ["/", "/b"]

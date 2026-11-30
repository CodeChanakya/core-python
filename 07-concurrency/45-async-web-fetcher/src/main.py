"""Eight demos of asyncio. The pages come from a tiny server in this same program."""
import asyncio

from fetcher.client import FetchError, FetchTimeout, fetch
from fetcher.fetching import crawl, fetch_all, fetch_first
from fetcher.server import FakeSite

HOST = "127.0.0.1"


def page(title, *links):
    anchors = "".join(f'<a href="{link}">link</a>' for link in links)
    return 200, f"<html><head><title>{title}</title></head><body>{anchors}</body></html>"


SHOP = {
    "/": page("Home", "/about", "/products", "/contact"),
    "/about": page("About us", "/", "/team"),                                   # /team does not exist
    "/products": page("Products", "/products/lamp", "/products/pen", "/products/desk"),
    "/products/lamp": page("Lamp", "/products"),
    "/products/pen": page("Pen", "/products", "https://elsewhere.example/"),     # an outside link is ignored
    "/products/desk": page("Desk", "../products"),                               # a relative link
    "/contact": page("Contact", "mailto:shop@example.test", "#top", "/"),
}


async def greeting():
    return "hello"


async def main():
    print("1. A coroutine does nothing until it is awaited")
    coroutine = greeting()
    print("   calling greeting() gives:", type(coroutine).__name__)
    print("   awaiting it gives      :", await coroutine)
    print()

    async with FakeSite(SHOP) as site:
        site.pages["/ok"] = page("Fine")
        print("2. Fetching one page")
        response = await fetch(HOST, site.port, "/about")
        print("   status:", response.status, response.reason, "| body starts:", response.body[:35] + "...")
        print()

        print("3. Four pages that each wait for all four to be in flight together")
        for number in range(1, 5):
            site.pages[f"/together/{number}"] = page(f"Page {number}")
            site.meets[f"/together/{number}"] = 4
        site.reset_stats()
        outcomes = await fetch_all(HOST, site.port, [f"/together/{n}" for n in range(1, 5)])
        print("   results, in order      :", [o.describe() for o in outcomes])
        print("   most in flight at once :", site.max_in_flight, "(one at a time, this could never finish)")
        site.meets["/pair"] = 2
        site.pages["/pair"] = page("Pair")
        try:
            await fetch(HOST, site.port, "/pair", timeout=0.3)
        except FetchTimeout as error:
            print("   one at a time          :", error)
        both = await asyncio.gather(fetch(HOST, site.port, "/pair"), fetch(HOST, site.port, "/pair"))
        print("   two together           :", [r.status for r in both])
        print()

        print("4. At most 2 at a time, for 6 pages")
        for number in range(1, 7):
            site.pages[f"/limited/{number}"] = page(f"Page {number}")
            site.meets[f"/limited/{number}"] = 2
        site.reset_stats()
        outcomes = await fetch_all(HOST, site.port, [f"/limited/{n}" for n in range(1, 7)], limit=2)
        print("   all fetched            :", all(o.ok for o in outcomes))
        print("   most in flight at once :", site.max_in_flight)
        print()

        print("5. Failures become results, one per page")
        site.hangs.add("/hang")
        for outcome in await fetch_all(HOST, site.port, ["/ok", "/missing", "/hang"], timeout=0.2):
            print(f"   {outcome.path:<9} {outcome.describe()}")
        print()

        print("6. First answer wins, the other fetch is cancelled")
        site.pages.update({"/fast": page("Fast"), "/slow": page("Slow")})
        site.holds.update({"/fast": asyncio.Event(), "/slow": asyncio.Event()})
        site.reset_stats()
        race = asyncio.create_task(fetch_first(HOST, site.port, ["/slow", "/fast"]))
        await site.wait_for_requests(2)
        site.holds["/fast"].set()
        winner, response, cancelled = await race
        print("   winner   :", winner, response.status)
        print("   cancelled:", cancelled)
        print()

        print("7. Crawling the shop, level by level")
        print(f"   {'page':<16}{'status':<14}{'links':>5}  title")
        for found in await crawl(HOST, site.port, "/"):
            print(f"   {found.path:<16}{found.status:<14}{found.links:>5}  {found.title}")
        print()

    print("8. A server that is not there")
    async with FakeSite() as gone:
        port = gone.port
    try:
        await fetch(HOST, port, "/")
    except FetchError as error:
        print("   ", error)


if __name__ == "__main__":
    asyncio.run(main())

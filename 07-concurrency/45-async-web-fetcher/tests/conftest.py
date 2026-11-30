import asyncio

import pytest

from fetcher.server import FakeSite

HOST = "127.0.0.1"


def serve(pages, scenario, *, setup=None):
    """Run `await scenario(site)` against a fake site, in one fresh event loop. No plugin needed."""
    async def go():
        async with FakeSite(pages) as site:
            if setup:
                setup(site)
            async with asyncio.timeout(30):                       # a bug fails the test, it does not hang it
                return await scenario(site)
    return asyncio.run(go())


@pytest.fixture
def run():
    return serve

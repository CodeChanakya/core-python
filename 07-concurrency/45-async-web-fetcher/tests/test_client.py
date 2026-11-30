import asyncio

import pytest

from conftest import HOST
from fetcher.client import FetchError, FetchTimeout, Response, fetch, parse_response
from fetcher.server import FakeSite


def test_parse_a_response():
    raw = b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nhello"
    assert parse_response(raw) == Response(200, "OK", "hello")


def test_parse_keeps_a_body_with_blank_lines_and_odd_bytes():
    raw = b"HTTP/1.1 200 OK\r\n\r\nline1\r\n\r\nline2 \xff"
    assert parse_response(raw).body == "line1\r\n\r\nline2 �"


@pytest.mark.parametrize("raw", [b"", b"nonsense", b"HTTP/1.1 200 OK", b"HTTP/1.1 abc OK\r\n\r\n", b"FTP 200 OK\r\n\r\n", b"HTTP/1.1\r\n\r\n"])
def test_parse_refuses_what_is_not_http(raw):
    with pytest.raises(FetchError):
        parse_response(raw)


def test_a_status_line_without_a_reason_is_fine():
    assert parse_response(b"HTTP/1.1 204\r\n\r\n") == Response(204, "", "")


def test_fetch_a_page(run):
    async def scenario(site):
        return await fetch(HOST, site.port, "/hello")
    assert run({"/hello": (200, "<title>Hi</title>")}, scenario) == Response(200, "OK", "<title>Hi</title>")


def test_a_missing_page_is_an_answer_not_an_error(run):
    async def scenario(site):
        return await fetch(HOST, site.port, "/nope")
    response = run({}, scenario)
    assert (response.status, response.reason) == (404, "Not Found")


def test_other_statuses(run):
    async def scenario(site):
        return (await fetch(HOST, site.port, "/boom")).status
    assert run({"/boom": (500, "oops")}, scenario) == 500


def test_a_large_page_arrives_whole(run):
    body = "x" * 300_000

    async def scenario(site):
        return (await fetch(HOST, site.port, "/big")).body
    assert run({"/big": (200, body)}, scenario) == body


def test_unicode_survives(run):
    async def scenario(site):
        return (await fetch(HOST, site.port, "/u")).body
    assert run({"/u": (200, "café ₹ 日本")}, scenario) == "café ₹ 日本"


def test_a_page_that_never_answers_times_out(run):
    async def scenario(site):
        with pytest.raises(FetchTimeout, match=r"no answer for /hang within 0.2 seconds"):
            await fetch(HOST, site.port, "/hang", timeout=0.2)

    run({}, scenario, setup=lambda site: site.hangs.add("/hang"))


def test_connection_refused():
    async def scenario():
        async with FakeSite() as gone:
            port = gone.port
        with pytest.raises(FetchError, match="connection refused"):
            await fetch(HOST, port, "/")
    asyncio.run(scenario())


def test_the_request_the_server_sees(run):
    async def scenario(site):
        await fetch(HOST, site.port, "/some/path")
        return site.log
    assert run({}, scenario) == ["/some/path"]

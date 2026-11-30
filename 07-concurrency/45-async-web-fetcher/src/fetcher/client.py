"""A small HTTP client on asyncio streams."""
import asyncio
import contextlib
from dataclasses import dataclass


class FetchError(Exception):
    """The page could not be fetched."""


class FetchTimeout(FetchError):
    """The server did not answer in time."""


@dataclass(frozen=True)
class Response:
    status: int
    reason: str
    body: str


def parse_response(raw):
    head, separator, body = raw.partition(b"\r\n\r\n")
    if not separator:
        raise FetchError("the answer was not a complete HTTP response")
    status_line = head.split(b"\r\n", 1)[0].decode("latin-1")
    parts = status_line.split(" ", 2)
    if len(parts) < 2 or not parts[0].startswith("HTTP/") or not parts[1].isdigit():
        raise FetchError(f"strange status line: {status_line!r}")
    return Response(int(parts[1]), parts[2] if len(parts) == 3 else "", body.decode("utf-8", errors="replace"))


async def fetch(host, port, path, *, timeout=5.0):
    """GET a page. Raises FetchTimeout if no answer comes in `timeout` seconds, FetchError for any other problem."""
    try:
        async with asyncio.timeout(timeout):
            reader, writer = await asyncio.open_connection(host, port)
            try:
                request = f"GET {path} HTTP/1.1\r\nHost: {host}:{port}\r\nConnection: close\r\n\r\n"
                writer.write(request.encode("ascii"))
                await writer.drain()
                raw = await reader.read()                      # until the server closes the connection
            finally:
                writer.close()
                with contextlib.suppress(OSError):
                    await writer.wait_closed()
    except TimeoutError:
        raise FetchTimeout(f"no answer for {path} within {timeout} seconds") from None
    except ConnectionRefusedError:
        raise FetchError("connection refused") from None
    except OSError as error:
        raise FetchError(f"network error: {type(error).__name__}") from None
    return parse_response(raw)

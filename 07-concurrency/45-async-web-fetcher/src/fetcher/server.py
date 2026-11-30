"""A tiny web server for demos and tests. It runs in the same event loop as the client.

Some pages are special, so a test never has to guess about timing:
  holds[path] = event   the page answers only once the event is set
  meets[path] = n       the page answers only once n requests are in flight AT THE SAME TIME
  hangs.add(path)       the page never answers
"""
import asyncio

REASONS = {200: "OK", 404: "Not Found", 500: "Internal Server Error"}


class FakeSite:
    def __init__(self, pages=None):
        self.pages = dict(pages or {})            # path -> (status, html)
        self.holds = {}
        self.meets = {}
        self.hangs = set()
        self.log = []                             # every path asked for, in the order the requests arrived
        self.in_flight = 0
        self.max_in_flight = 0
        self.port = None
        self._server = None
        self._handlers = set()
        self._meeting = {}                        # n -> Event, set once n requests are waiting together

    async def __aenter__(self):
        self._server = await asyncio.start_server(self._handle, "127.0.0.1", 0)
        self.port = self._server.sockets[0].getsockname()[1]
        return self

    async def __aexit__(self, *exc_info):
        self._server.close()
        for handler in list(self._handlers):      # pages that never answer would keep the server open for ever
            handler.cancel()
        await asyncio.gather(*self._handlers, return_exceptions=True)
        await self._server.wait_closed()

    def reset_stats(self):
        """Start counting again. Also forgets earlier 'n requests together' meetings, which stay set once reached."""
        self.log.clear()
        self.max_in_flight = 0
        self._meeting.clear()

    async def wait_for_requests(self, count, timeout=10):
        """Wait until `count` requests have arrived (a test's way of saying 'they are all in flight now')."""
        async with asyncio.timeout(timeout):
            while len(self.log) < count:
                await asyncio.sleep(0)

    def _meeting_event(self, n):
        event = self._meeting.setdefault(n, asyncio.Event())
        if self.in_flight >= n:                   # already enough requests in flight: do not wait
            event.set()
        return event

    async def _handle(self, reader, writer):
        task = asyncio.current_task()
        self._handlers.add(task)
        try:
            request_line = await reader.readline()
            while await reader.readline() not in (b"\r\n", b"\n", b""):      # skip the headers
                pass
            parts = request_line.decode("latin-1").split()
            path = parts[1] if len(parts) >= 2 else "/"
            self.log.append(path)
            self.in_flight += 1
            self.max_in_flight = max(self.max_in_flight, self.in_flight)
            try:
                for n, event in self._meeting.items():
                    if self.in_flight >= n:
                        event.set()
                if path in self.hangs:
                    await asyncio.Event().wait()
                if path in self.holds:
                    await self.holds[path].wait()
                if path in self.meets:
                    async with asyncio.timeout(10):
                        await self._meeting_event(self.meets[path]).wait()
                status, html = self.pages.get(path, (404, "<title>Not Found</title>"))
            finally:
                self.in_flight -= 1
            data = html.encode("utf-8")
            head = (f"HTTP/1.1 {status} {REASONS.get(status, 'Status')}\r\nContent-Type: text/html; charset=utf-8\r\n"
                    f"Content-Length: {len(data)}\r\nConnection: close\r\n\r\n")
            writer.write(head.encode("ascii") + data)
            await writer.drain()
        finally:
            writer.close()
            self._handlers.discard(task)

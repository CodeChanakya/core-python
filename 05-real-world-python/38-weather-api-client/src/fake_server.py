"""A tiny weather service that runs inside this program, so no internet is needed."""
import http.server
import json
import threading
from urllib.parse import parse_qs, urlparse

WEATHER = {
    "paris": ("Paris", 14.5, "cloudy"),
    "london": ("London", 11.0, "rain"),
    "são paulo": ("São Paulo", 27.5, "sunny"),
    "oslo": ("Oslo", -3.0, "snow"),
}


class _Server(http.server.ThreadingHTTPServer):
    daemon_threads = True                      # a request still waiting must not stop the program from ending

    def handle_error(self, request, client_address):
        pass                                   # a client that gave up and hung up is not worth a traceback here


class _Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):      # the default prints one line per request to the screen
        pass

    def _send(self, status, text, content_type="application/json; charset=utf-8", headers=None):
        data = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status, payload, headers=None):
        self._send(status, json.dumps(payload, ensure_ascii=False), headers=headers)

    def _busy(self):
        """When the test or demo has asked for failures, answer 503 (service unavailable) and count it down."""
        if self.server.failures_left > 0:
            self.server.failures_left -= 1
            self._json(503, {"error": "try again later"}, headers={"Retry-After": "1"})
            return True
        return False

    def do_GET(self):
        self.server.requests.append(("GET", self.path))
        self.server.user_agent = self.headers.get("User-Agent")
        url = urlparse(self.path)
        if url.path == "/weather":
            if self._busy():
                return
            city = parse_qs(url.query).get("city", [""])[0].strip().lower()
            if not city:
                self._json(400, {"error": "city is required"})
            elif city not in WEATHER:
                self._json(404, {"error": f"unknown city {city!r}"})
            else:
                name, temp, conditions = WEATHER[city]
                self._json(200, {"city": name, "temp_c": temp, "conditions": conditions})
        elif url.path == "/slow":
            self.server.release.wait(5)        # waits until the server is stopped (or 5 seconds)
            self._json(200, {"ok": True})
        elif url.path == "/garbage":
            self._send(200, "this is not JSON", content_type="text/plain")
        else:
            self._json(404, {"error": "no such page"})

    def do_POST(self):
        self.server.requests.append(("POST", self.path))
        if self.path != "/alerts":
            self._json(404, {"error": "no such page"})
            return
        if self._busy():
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            city, message = body["city"], body["message"]
            if not isinstance(city, str) or not isinstance(message, str):
                raise TypeError
        except (ValueError, KeyError, TypeError):
            self._json(400, {"error": "send JSON with a city and a message"})
            return
        if not message.strip():
            self._json(400, {"error": "message is required"})
            return
        self.server.alerts.append((city, message))
        self._json(201, {"id": len(self.server.alerts)})


class FakeWeatherServer:
    """Use it with `with`: the server starts on a free port and stops again at the end of the block."""

    def __enter__(self):
        self.httpd = _Server(("127.0.0.1", 0), _Handler)    # port 0 means "any free port"
        self.httpd.requests = []
        self.httpd.alerts = []
        self.httpd.failures_left = 0
        self.httpd.user_agent = None
        self.httpd.release = threading.Event()
        self.thread = threading.Thread(target=self.httpd.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, error_type, error, traceback):
        self.httpd.release.set()               # let any waiting request finish
        self.httpd.shutdown()                  # stop serve_forever
        self.httpd.server_close()              # give the port back
        self.thread.join(timeout=2)
        return False

    @property
    def base_url(self):
        return f"http://127.0.0.1:{self.httpd.server_address[1]}"

    @property
    def requests(self):
        return list(self.httpd.requests)

    @property
    def alerts(self):
        return list(self.httpd.alerts)

    @property
    def user_agent(self):
        return self.httpd.user_agent

    def fail_next(self, count):
        """The next `count` weather or alert requests will be answered with 503."""
        self.httpd.failures_left = count

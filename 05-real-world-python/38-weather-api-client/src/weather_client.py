"""A small, careful client for the weather service."""
import json
import time
import urllib.request
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode


class WeatherError(Exception):
    """Base class: catch this to catch every problem the client can report."""


class CityNotFound(WeatherError):
    pass


class ServiceUnavailable(WeatherError):
    """The server could not be reached, was too slow, or kept answering 5xx (its own fault)."""


class BadResponse(WeatherError):
    """The server answered, but not with what the client expected."""


@dataclass(frozen=True)
class Weather:
    city: str
    temp_c: float
    conditions: str

    @property
    def temp_f(self):
        return round(self.temp_c * 9 / 5 + 32, 1)

    def __str__(self):
        return f"{self.city}: {self.temp_c:.1f}°C ({self.temp_f:.1f}°F), {self.conditions}"


def parse_weather(text):
    """Turn the reply text into a Weather, or raise BadResponse. No network needed, so it is easy to test."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise BadResponse("the reply is not JSON") from None
    if not isinstance(data, dict):
        raise BadResponse("the reply is not a JSON object")
    try:
        return Weather(str(data["city"]), float(data["temp_c"]), str(data["conditions"]))
    except (KeyError, TypeError, ValueError):
        raise BadResponse("the reply is missing city, temp_c or conditions") from None


class WeatherClient:
    def __init__(self, base_url, timeout=2.0, retries=2, sleep=time.sleep, proxies=None):
        """timeout: seconds to wait for the server. retries: extra attempts for a GET that fails.
        sleep: the function used to wait between attempts, so tests can replace it and run instantly.
        proxies: None uses the computer's proxy settings; {} never uses a proxy (right for 127.0.0.1)."""
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.retries = retries
        self.sleep = sleep
        self.attempts = 0                                  # every HTTP call made, including retries
        handler = urllib.request.ProxyHandler(proxies) if proxies is not None else None
        self._opener = urllib.request.build_opener(*([handler] if handler else []))

    def _request(self, method, path, body=None):
        """Send one request, with retries for GET. Returns (status, text) for 2xx and 4xx replies.

        5xx replies and network trouble are the server's side, so a GET is tried again after a growing
        pause. A POST is not retried: sending it twice could create the same thing twice."""
        allowed = self.retries + 1 if method == "GET" else 1
        delay = 0.1
        for attempt in range(allowed):
            if attempt:
                self.sleep(delay)
                delay *= 2
            self.attempts += 1
            request = urllib.request.Request(
                self.base_url + path, method=method, headers={"User-Agent": "CodeChanakya-WeatherClient/1.0"},
                data=None if body is None else json.dumps(body).encode("utf-8"))
            if body is not None:
                request.add_header("Content-Type", "application/json")
            try:
                with self._opener.open(request, timeout=self.timeout) as response:
                    return response.status, response.read().decode("utf-8")
            except HTTPError as error:                     # urlopen raises for 4xx and 5xx replies
                with error:
                    text = error.read().decode("utf-8", "replace")
                if error.code < 500:
                    return error.code, text                # our mistake: asking again will not help
            except (URLError, TimeoutError, ConnectionError):
                pass                                       # could not connect, or too slow: try again
        raise ServiceUnavailable(f"no good answer from the service after {allowed} attempt(s)")

    def get_weather(self, city):
        city = city.strip()
        if not city:
            raise ValueError("city is required")           # no point asking the server
        status, text = self._request("GET", "/weather?" + urlencode({"city": city}))
        if status == 404:
            raise CityNotFound(city)
        if status != 200:
            raise BadResponse(f"unexpected status {status}")
        return parse_weather(text)

    def get_json(self, path):
        status, text = self._request("GET", path)
        if status != 200:
            raise BadResponse(f"unexpected status {status}")
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            raise BadResponse("the reply is not JSON") from None

    def post_alert(self, city, message):
        """Create an alert and return its id."""
        status, text = self._request("POST", "/alerts", {"city": city, "message": message})
        if status != 201:
            try:
                reason = json.loads(text).get("error", text)
            except (json.JSONDecodeError, AttributeError):
                reason = text
            raise BadResponse(f"the server refused the alert: {reason}")
        return json.loads(text)["id"]

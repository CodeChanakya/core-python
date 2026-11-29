"""Starts the fake server, then makes good calls, bad calls, retries and a timeout."""
from fake_server import FakeWeatherServer
from weather_client import (BadResponse, CityNotFound, ServiceUnavailable, WeatherClient,
                            WeatherError, parse_weather)


def attempt(label, call):
    """Run a call and print either its result or the kind of error it raised."""
    try:
        print(f"   {label:24}->", call())
    except WeatherError as error:
        print(f"   {label:24}-> {type(error).__name__}: {error}")
    except ValueError as error:
        print(f"   {label:24}-> ValueError: {error}")


def main():
    with FakeWeatherServer() as server:
        pauses = []                                         # what the client would have slept, instead of sleeping
        client = WeatherClient(server.base_url, timeout=2.0, retries=2, sleep=pauses.append, proxies={})

        print("1. A normal call")
        print("  ", client.get_weather("Paris"))
        print("   the server saw:", server.requests[-1], "| User-Agent:", server.user_agent)
        print()

        print("2. Awkward but valid input")
        for city in [" oslo ", "São Paulo", "LONDON"]:
            print("  ", client.get_weather(city))
        print("   'São Paulo' travelled as:", server.requests[-2][1])
        print()

        print("3. Calls that cannot succeed (never retried)")
        before = client.attempts
        attempt("unknown city", lambda: client.get_weather("Atlantis"))
        attempt("empty city", lambda: client.get_weather("   "))
        attempt("reply that is not JSON", lambda: client.get_json("/garbage"))
        attempt("missing page", lambda: client.get_json("/nowhere"))
        print("   HTTP calls made for those four:", client.attempts - before, "(the empty city never left the program)")
        print()

        print("4. A busy server (503) is retried with growing pauses")
        server.fail_next(2)
        before = client.attempts
        print("  ", client.get_weather("Paris"), "| attempts:", client.attempts - before, "| pauses:", pauses)
        pauses.clear()
        server.fail_next(5)
        before = client.attempts
        attempt("server stays busy", lambda: client.get_weather("Paris"))
        print("   attempts:", client.attempts - before, "| pauses:", pauses)
        server.fail_next(0)
        print()

        print("5. Posting is not retried")
        pauses.clear()
        print("   alert ids:", client.post_alert("Oslo", "ice on roads"), client.post_alert("Paris", "storm"))
        server.fail_next(1)
        before = client.attempts
        attempt("busy server, POST", lambda: client.post_alert("Oslo", "again"))
        print("   attempts:", client.attempts - before, "| pauses:", pauses, "| alerts stored:", server.alerts)
        attempt("empty message", lambda: client.post_alert("Oslo", "  "))
        print()

        print("6. A server that is too slow")
        slow = WeatherClient(server.base_url, timeout=0.2, retries=1, sleep=pauses.append, proxies={})
        pauses.clear()
        attempt("timeout 0.2 s, 1 retry", lambda: slow.get_json("/slow"))
        print("   pauses:", pauses)
        print()

    print("7. After the server has stopped")
    attempt("connection refused", lambda: WeatherClient(server.base_url, retries=0, proxies={}).get_weather("Paris"))
    print()

    print("8. Reading a reply needs no network at all")
    print("  ", parse_weather('{"city": "Rome", "temp_c": 20, "conditions": "sunny"}'))
    for label, text in [("not JSON", "<html>"), ("a list", "[1, 2]"), ("missing key", '{"city": "Rome"}'),
                        ("text for a number", '{"city": "Rome", "temp_c": "warm", "conditions": "x"}')]:
        attempt(label, lambda: parse_weather(text))


if __name__ == "__main__":
    main()

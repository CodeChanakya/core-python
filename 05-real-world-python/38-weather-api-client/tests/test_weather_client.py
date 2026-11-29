import json
import unittest
from urllib.parse import quote

from fake_server import FakeWeatherServer
from weather_client import (BadResponse, CityNotFound, ServiceUnavailable, Weather, WeatherClient,
                            WeatherError, parse_weather)


class ServerCase(unittest.TestCase):
    def setUp(self):
        self.server = FakeWeatherServer()
        self.server.__enter__()
        self.addCleanup(self.server.__exit__, None, None, None)
        self.pauses = []
        self.client = self.make()

    def make(self, **options):
        options.setdefault("sleep", self.pauses.append)
        return WeatherClient(self.server.base_url, proxies={}, **options)


class ParseTest(unittest.TestCase):
    def test_good_reply(self):
        self.assertEqual(parse_weather('{"city": "Rome", "temp_c": 20, "conditions": "sunny"}'),
                         Weather("Rome", 20.0, "sunny"))

    def test_bad_replies(self):
        for text in ["", "<html>", "[1]", "null", '"text"', "{}", '{"city": "R"}',
                     '{"city": "R", "temp_c": "warm", "conditions": "x"}',
                     '{"city": "R", "temp_c": null, "conditions": "x"}']:
            with self.assertRaises(BadResponse, msg=text):
                parse_weather(text)

    def test_temperatures(self):
        self.assertEqual(Weather("X", 0.0, "c").temp_f, 32.0)
        self.assertEqual(Weather("X", 100.0, "c").temp_f, 212.0)
        self.assertEqual(Weather("X", -40.0, "c").temp_f, -40.0)
        self.assertEqual(Weather("X", 14.5, "c").temp_f, 58.1)

    def test_text_form(self):
        self.assertEqual(str(Weather("Oslo", -3.0, "snow")), "Oslo: -3.0°C (26.6°F), snow")

    def test_error_family(self):
        for error in (CityNotFound, ServiceUnavailable, BadResponse):
            self.assertTrue(issubclass(error, WeatherError))


class GoodCallTest(ServerCase):
    def test_known_city(self):
        self.assertEqual(self.client.get_weather("Paris"), Weather("Paris", 14.5, "cloudy"))
        self.assertEqual(self.server.requests, [("GET", "/weather?city=Paris")])

    def test_case_and_spaces_do_not_matter(self):
        self.assertEqual(self.client.get_weather("  oSLo ").city, "Oslo")

    def test_accents_are_encoded_on_the_way(self):
        self.assertEqual(self.client.get_weather("São Paulo").conditions, "sunny")
        self.assertEqual(self.server.requests[0][1], "/weather?city=S%C3%A3o+Paulo")

    def test_symbols_in_a_city_are_encoded(self):
        with self.assertRaises(CityNotFound):
            self.client.get_weather("A&B=C?d")
        self.assertEqual(self.server.requests[0][1], "/weather?city=A%26B%3DC%3Fd")

    def test_the_client_names_itself(self):
        self.client.get_weather("Paris")
        self.assertEqual(self.server.user_agent, "CodeChanakya-WeatherClient/1.0")

    def test_trailing_slash_in_the_base_url(self):
        client = WeatherClient(self.server.base_url + "/", proxies={})
        self.assertEqual(client.get_weather("Paris").city, "Paris")


class ErrorTest(ServerCase):
    def test_unknown_city(self):
        with self.assertRaises(CityNotFound) as caught:
            self.client.get_weather("Atlantis")
        self.assertEqual(str(caught.exception), "Atlantis")

    def test_blank_city_is_not_sent(self):
        for city in ["", "   "]:
            with self.assertRaises(ValueError):
                self.client.get_weather(city)
        self.assertEqual(self.server.requests, [])
        self.assertEqual(self.client.attempts, 0)

    def test_a_4xx_reply_is_not_retried(self):
        with self.assertRaises(CityNotFound):
            self.client.get_weather("Atlantis")
        self.assertEqual((self.client.attempts, self.pauses), (1, []))

    def test_reply_that_is_not_json(self):
        with self.assertRaisesRegex(BadResponse, "not JSON"):
            self.client.get_json("/garbage")

    def test_unknown_page(self):
        with self.assertRaisesRegex(BadResponse, "404"):
            self.client.get_json("/nowhere")

    def test_get_json_returns_data(self):
        self.assertEqual(self.client.get_json("/weather?city=oslo")["temp_c"], -3.0)


class RetryTest(ServerCase):
    def test_busy_server_then_success(self):
        self.server.fail_next(2)
        self.assertEqual(self.client.get_weather("Paris").city, "Paris")
        self.assertEqual((self.client.attempts, self.pauses), (3, [0.1, 0.2]))

    def test_gives_up_after_the_allowed_attempts(self):
        self.server.fail_next(10)
        with self.assertRaisesRegex(ServiceUnavailable, "3 attempt"):
            self.client.get_weather("Paris")
        self.assertEqual((self.client.attempts, self.pauses), (3, [0.1, 0.2]))
        self.assertEqual(len(self.server.requests), 3)

    def test_no_retries_allowed(self):
        client = self.make(retries=0)
        self.server.fail_next(1)
        with self.assertRaises(ServiceUnavailable):
            client.get_weather("Paris")
        self.assertEqual((client.attempts, self.pauses), (1, []))

    def test_pauses_double(self):
        client = self.make(retries=4)
        self.server.fail_next(4)
        client.get_weather("Paris")
        self.assertEqual(self.pauses, [0.1, 0.2, 0.4, 0.8])

    def test_post_is_never_retried(self):
        self.server.fail_next(1)
        with self.assertRaises(ServiceUnavailable):
            self.client.post_alert("Oslo", "ice")
        self.assertEqual((self.client.attempts, self.pauses, self.server.alerts), (1, [], []))

    def test_timeout(self):
        client = self.make(timeout=0.2, retries=1)
        with self.assertRaises(ServiceUnavailable):
            client.get_json("/slow")
        self.assertEqual((client.attempts, self.pauses), (2, [0.1]))

    def test_connection_refused(self):
        with FakeWeatherServer() as other:
            url = other.base_url
        with self.assertRaises(ServiceUnavailable):
            WeatherClient(url, retries=0, proxies={}).get_weather("Paris")


class PostTest(ServerCase):
    def test_ids_count_up(self):
        self.assertEqual(self.client.post_alert("Oslo", "ice"), 1)
        self.assertEqual(self.client.post_alert("Paris", "storm"), 2)
        self.assertEqual(self.server.alerts, [("Oslo", "ice"), ("Paris", "storm")])

    def test_refused_alert_explains_why(self):
        with self.assertRaisesRegex(BadResponse, "message is required"):
            self.client.post_alert("Oslo", "   ")
        self.assertEqual(self.server.alerts, [])

    def test_server_rejects_bad_bodies(self):
        import urllib.request
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        for body in [b"not json", b"{}", b'{"city": 1, "message": "x"}', b""]:
            request = urllib.request.Request(self.server.base_url + "/alerts", data=body, method="POST")
            with self.assertRaises(urllib.error.HTTPError) as caught:
                opener.open(request, timeout=2)
            with caught.exception:
                self.assertEqual(caught.exception.code, 400, body)


class ServerTest(unittest.TestCase):
    def test_server_stops_and_frees_its_thread(self):
        with FakeWeatherServer() as server:
            thread = server.thread
            self.assertTrue(thread.is_alive())
        self.assertFalse(thread.is_alive())

    def test_each_server_gets_its_own_port(self):
        with FakeWeatherServer() as a, FakeWeatherServer() as b:
            self.assertNotEqual(a.base_url, b.base_url)

    def test_requests_are_recorded_in_order(self):
        with FakeWeatherServer() as server:
            client = WeatherClient(server.base_url, proxies={})
            client.get_weather("Paris")
            client.post_alert("Oslo", "x")
            self.assertEqual([m for m, _ in server.requests], ["GET", "POST"])


if __name__ == "__main__":
    unittest.main()

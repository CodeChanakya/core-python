import unittest

from solution import backoff_delays, build_url, parse_retry_after


class SolutionTest(unittest.TestCase):
    def test_build_url(self):
        self.assertEqual(build_url("http://x.io/", "/weather", city="São Paulo"), "http://x.io/weather?city=S%C3%A3o+Paulo")
        self.assertEqual(build_url("http://x.io", "weather"), "http://x.io/weather")

    def test_build_url_skips_none_and_repeats_lists(self):
        self.assertEqual(build_url("http://x.io", "a", q="x", page=None), "http://x.io/a?q=x")
        self.assertEqual(build_url("http://x.io", "a", tag=["a", "b"]), "http://x.io/a?tag=a&tag=b")

    def test_build_url_encodes_symbols(self):
        self.assertEqual(build_url("http://x.io", "a", q="a&b=c"), "http://x.io/a?q=a%26b%3Dc")

    def test_backoff(self):
        self.assertEqual(backoff_delays(4), [0.1, 0.2, 0.4, 0.8])
        self.assertEqual(backoff_delays(0), [])
        self.assertEqual(backoff_delays(5, first=0.5, maximum=1.0), [0.5, 1.0, 1.0, 1.0, 1.0])
        self.assertEqual(backoff_delays(3, first=1, factor=3), [1, 1.0, 1.0])

    def test_retry_after(self):
        self.assertEqual(parse_retry_after("3"), 3)
        self.assertEqual(parse_retry_after(" 0 "), 0)
        self.assertEqual(parse_retry_after(5), 5)
        for bad in [None, "", "soon", "-4", "1.5", "Wed, 21 Oct 2026 07:28:00 GMT"]:
            self.assertIsNone(parse_retry_after(bad), bad)


if __name__ == "__main__":
    unittest.main()

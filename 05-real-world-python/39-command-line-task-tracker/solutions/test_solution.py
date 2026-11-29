import argparse
import contextlib
import io
import logging
import unittest

from solution import ListHandler, level_for, make_parser, percent


class SolutionTest(unittest.TestCase):
    def test_percent(self):
        self.assertEqual((percent("0"), percent("100"), percent(" 25 ")), (0, 100, 25))
        for bad in ["-1", "101", "abc", "2.5", ""]:
            with self.assertRaises(argparse.ArgumentTypeError, msg=bad):
                percent(bad)

    def test_parser(self):
        args = make_parser().parse_args(["10", "--percent", "25"])
        self.assertEqual((args.price, args.percent), (10.0, 25))
        self.assertEqual(make_parser().parse_args(["5"]).percent, 0)

    def test_parser_rejects_a_bad_percentage(self):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            with self.assertRaises(SystemExit) as caught:
                make_parser().parse_args(["10", "--percent", "150"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("0 to 100", err.getvalue())

    def test_levels(self):
        self.assertEqual([level_for(v, False) for v in (0, 1, 2, 5)],
                         [logging.WARNING, logging.INFO, logging.DEBUG, logging.DEBUG])
        self.assertEqual([level_for(v, True) for v in (0, 3)], [logging.ERROR, logging.ERROR])

    def test_list_handler(self):
        logger = logging.getLogger("solution-demo")
        handler = ListHandler()
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False
        self.addCleanup(logger.removeHandler, handler)
        logger.debug("hidden")
        logger.info("count is %d", 3)
        logger.error("bad")
        self.assertEqual(handler.messages, ["INFO: count is 3", "ERROR: bad"])


if __name__ == "__main__":
    unittest.main()

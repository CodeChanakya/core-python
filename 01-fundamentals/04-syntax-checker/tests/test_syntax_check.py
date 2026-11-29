import unittest

from syntax_check import check_name, check_source, count_statements


class CheckSourceTest(unittest.TestCase):
    def test_valid_code(self):
        self.assertEqual(check_source("x = 1\nprint(x)"), "ok")

    def test_empty_source_is_valid(self):
        self.assertEqual(check_source(""), "ok")

    def test_missing_colon(self):
        self.assertEqual(check_source("if True\n    pass"), "SyntaxError at line 1")

    def test_block_not_indented(self):
        self.assertEqual(check_source("if True:\npass"), "IndentationError at line 2")

    def test_unexpected_indent(self):
        self.assertEqual(check_source("x = 1\n    y = 2"), "IndentationError at line 2")

    def test_unclosed_bracket(self):
        self.assertEqual(check_source("x = (1 +\n     2"), "SyntaxError at line 1")

    def test_keyword_used_as_a_name(self):
        self.assertEqual(check_source("class = 5"), "SyntaxError at line 1")

    def test_code_is_checked_but_never_run(self):
        # If this ran, it would raise ZeroDivisionError. It is only checked.
        self.assertEqual(check_source("1 / 0"), "ok")

    def test_runtime_errors_are_not_syntax_errors(self):
        self.assertEqual(check_source("print(undefined_name)"), "ok")


class CheckNameTest(unittest.TestCase):
    def test_snake_case(self):
        self.assertEqual(check_name("total_price"), "ok")

    def test_leading_underscore_is_fine(self):
        self.assertEqual(check_name("_hidden"), "ok")

    def test_camel_case_is_valid_but_not_the_style(self):
        self.assertEqual(check_name("TotalPrice"), "valid, but not snake_case")

    def test_digit_first(self):
        self.assertEqual(check_name("2fast"), "not a valid name")

    def test_space_inside(self):
        self.assertEqual(check_name("total price"), "not a valid name")

    def test_keywords(self):
        for word in ("for", "class", "None", "True"):
            self.assertEqual(check_name(word), "a reserved word", word)

    def test_empty_name(self):
        self.assertEqual(check_name(""), "not a valid name")


class CountStatementsTest(unittest.TestCase):
    def test_semicolons_make_more_statements_on_one_line(self):
        self.assertEqual(count_statements("a = 1; b = 2; c = 3"), 3)

    def test_one_statement_over_many_lines(self):
        self.assertEqual(count_statements("x = (1 +\n 2 +\n 3)"), 1)

    def test_a_block_counts_once(self):
        self.assertEqual(count_statements("if True:\n    a = 1\n    b = 2"), 1)

    def test_comments_do_not_count(self):
        self.assertEqual(count_statements("# only a comment\n"), 0)


if __name__ == "__main__":
    unittest.main()

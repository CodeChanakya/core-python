"""Asks Python whether a piece of source code is valid, without running it."""
import keyword
import re


def check_source(source):
    """Return 'ok', or the kind of error and its line, such as 'SyntaxError at line 2'.

    compile() reads the source and builds the program, but does not run it,
    so even `import os; os.remove(...)` is safe to check. Only the kind of
    error and the line are reported. The wording of the message differs
    between Python versions, but the kind and the line are stable.
    """
    try:
        compile(source, "<snippet>", "exec")
    except SyntaxError as error:  # IndentationError is a kind of SyntaxError
        return f"{type(error).__name__} at line {error.lineno}"
    return "ok"


def check_name(name):
    """Say whether `name` can be used as a variable name, and whether it follows the style.

    Returns one of: 'ok', 'not a valid name', 'a reserved word', 'valid, but not snake_case'.
    """
    if not name.isidentifier():
        return "not a valid name"
    if keyword.iskeyword(name):
        return "a reserved word"
    if not re.fullmatch(r"_?[a-z][a-z0-9_]*|_", name):
        return "valid, but not snake_case"
    return "ok"


def count_statements(source):
    """How many top-level statements does this source have?

    Several statements can share one line with a semicolon, and one
    statement can take several lines. A statement is what Python counts,
    not a line.
    """
    import ast
    return len(ast.parse(source).body)

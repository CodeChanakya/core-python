"""A calculator that turns every failure into a clear message instead of a crash."""
import math


class CalcError(Exception):
    """The base of all calculator errors. Catch this to catch any of them."""


class ParseError(CalcError):
    """The text could not be understood."""


class MathDomainError(CalcError):
    """The numbers are fine, but the operation is not defined for them."""


OPERATORS = ("+", "-", "*", "/", "//", "%", "**")


def parse_number(text):
    """Turn text into a number. Whole numbers stay whole, others become floats."""
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        pass                                           # not a whole number: try a decimal
    try:
        return float(text)
    except ValueError as error:
        # `from error` keeps the original error attached as the cause
        raise ParseError(f"{text!r} is not a number") from error


def apply(operator, left, right):
    """Do one operation. Raises CalcError (or a subclass) for anything that cannot be done."""
    try:
        if operator == "+":
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if operator == "/":
            return left / right
        if operator == "//":
            return left // right
        if operator == "%":
            return left % right
        if operator == "**":
            if abs(right) > 1000:                      # a guard: 2 ** 100000000 would take ages and fill memory
                raise MathDomainError("the exponent is too large")
            return left ** right
    except ZeroDivisionError as error:
        raise MathDomainError("cannot divide by zero") from error
    except OverflowError as error:
        raise MathDomainError("the result is too large") from error
    raise ParseError(f"unknown operator {operator!r}")


def square_root(value):
    """The square root, with a calculator error for a negative number."""
    if value < 0:
        raise MathDomainError("cannot take the square root of a negative number")
    return math.sqrt(value)


def evaluate(line):
    """Evaluate 'left operator right', such as '12 + 7' or 'sqrt 16'."""
    parts = line.split()
    if len(parts) == 2 and parts[0] == "sqrt":
        return square_root(parse_number(parts[1]))
    if len(parts) != 3:
        raise ParseError("write it as: number operator number")
    left, operator, right = parts
    return apply(operator, parse_number(left), parse_number(right))


def run_line(line):
    """Never raises. Returns a line of text for the user, whatever they typed."""
    try:
        result = evaluate(line)
    except ParseError as error:                        # most specific first
        return f"cannot read that: {error}"
    except CalcError as error:                         # then the base class
        return f"cannot calculate: {error}"
    else:                                              # runs only when NO error happened
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        return f"{line.strip()} = {result}"


def attempt(function, *args, log):
    """Call `function`. Returns ('ok', value) or ('failed', error text).
    `log` records the order of events, to show when else and finally run."""
    try:
        log.append("try")
        value = function(*args)
    except (CalcError, ValueError) as error:
        log.append("except")
        return "failed", str(error)
    else:
        log.append("else")
        return "ok", value
    finally:
        log.append("finally")                          # always runs, even after return


def safe_divide(a, b, default=None):
    """a / b, or `default` when b is zero. 'Ask forgiveness': try it, and handle the failure."""
    try:
        return a / b
    except ZeroDivisionError:
        return default


def first_number(texts):
    """The first text that is a number, or None. Errors are used as a signal and then dropped."""
    for text in texts:
        try:
            return parse_number(text)
        except ParseError:
            continue
    return None

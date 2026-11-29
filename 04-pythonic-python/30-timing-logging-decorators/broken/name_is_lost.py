def log_calls(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    """Add two numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)

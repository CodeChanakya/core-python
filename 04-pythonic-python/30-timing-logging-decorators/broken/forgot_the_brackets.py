def retry(times=3):
    def decorator(function):
        def wrapper(*args, **kwargs):
            return function(*args, **kwargs)
        return wrapper
    return decorator

@retry
def add(a, b):
    return a + b

print(add(1, 2))

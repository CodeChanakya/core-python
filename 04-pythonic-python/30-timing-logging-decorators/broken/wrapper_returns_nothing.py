def shout(function):
    def wrapper(*args, **kwargs):
        function(*args, **kwargs)          # the result is thrown away
    return wrapper

@shout
def greeting(name):
    return "hello " + name

print(greeting("Asha"))

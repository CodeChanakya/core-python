from concurrent.futures import ThreadPoolExecutor


def fail():
    raise ValueError("boom")


with ThreadPoolExecutor(max_workers=1) as pool:
    future = pool.submit(fail)
    print("task submitted, and nothing was printed: the error is stored in the future")
print("the program carried on as if all was well")
print("future.exception():", repr(future.exception()))
try:
    future.result()
except ValueError as error:
    print("future.result() raises it:", error)

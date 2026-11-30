import asyncio
import warnings


async def greet():
    return "hello"


async def main():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = greet()                       # forgot `await`
        print("result is a", type(result).__name__, "and not the string 'hello'")
        del result                             # dropped without ever running
    print("Python warns:", caught[0].category.__name__, "-", caught[0].message)
    print("with await:", await greet())


asyncio.run(main())

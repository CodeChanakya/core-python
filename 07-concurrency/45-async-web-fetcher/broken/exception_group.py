import asyncio


async def bad():
    raise ValueError("boom")


async def main():
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(bad())
    except ValueError:
        print("plain `except ValueError` caught it")
    except ExceptionGroup as group_error:
        print("plain `except ValueError` did NOT catch it. What arrived:", type(group_error).__name__)

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(bad())
    except* ValueError as group_error:
        print("`except* ValueError` caught:", [str(e) for e in group_error.exceptions])


asyncio.run(main())

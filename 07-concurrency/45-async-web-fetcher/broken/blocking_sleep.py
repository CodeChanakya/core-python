import asyncio
import time


async def run(label, pause):
    ticks = 0

    async def heartbeat():
        nonlocal ticks
        while True:
            ticks += 1
            await asyncio.sleep(0.01)

    beat = asyncio.create_task(heartbeat())
    await asyncio.sleep(0)                     # let the heartbeat start
    ticks = 0
    await pause()
    print(f"{label:<26} heartbeat ticked while we paused: {ticks > 3}")
    beat.cancel()


async def blocking():
    time.sleep(0.2)                            # blocks the whole event loop: nothing else can run


async def friendly():
    await asyncio.sleep(0.2)                   # hands control back, so other tasks can run


async def main():
    await run("time.sleep(0.2)", blocking)
    await run("await asyncio.sleep(0.2)", friendly)


asyncio.run(main())
print("One blocking call in async code freezes every other task, however many there are.")

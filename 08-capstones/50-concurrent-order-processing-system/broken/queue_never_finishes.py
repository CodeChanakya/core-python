import asyncio


async def main():
    queue = asyncio.Queue()
    for number in range(3):
        queue.put_nowait(number)

    async def worker():
        while True:
            await queue.get()
            # forgot: queue.task_done()

    task = asyncio.create_task(worker())
    try:
        await asyncio.wait_for(queue.join(), timeout=0.3)
    except TimeoutError:
        print("queue.join() never returned: the queue is empty but task_done() was never called")
    finally:
        task.cancel()
    print("Every get() needs exactly one task_done(), even when the work fails. Put it in a finally block.")


asyncio.run(main())

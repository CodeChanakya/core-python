import asyncio

stock = {"MS-2": 1}                                  # one mouse left


async def sell(who):
    have = stock["MS-2"]                             # read...
    await asyncio.sleep(0)                           # ...a pretend database call: another task runs here...
    if have >= 1:
        stock["MS-2"] = have - 1                     # ...write, using what we read BEFORE the other task ran
        return f"{who} got it"
    return f"{who} was told it is sold out"


async def main():
    print(await asyncio.gather(sell("Asha"), sell("Ravi")))
    print("stock left:", stock["MS-2"], "<- the last mouse was sold twice")
    print("asyncio has no threads here, but an await is a place where other tasks run. Guard check-then-update with an asyncio.Lock.")


asyncio.run(main())

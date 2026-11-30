"""Stock. `reserve` has an `await` between reading the stock and writing it, like a real database call would."""
import asyncio


class Inventory:
    def __init__(self, stock, *, safe=True):
        self._stock = dict(stock)
        self._lock = asyncio.Lock() if safe else None       # safe=False exists only to SHOW the race

    def available(self, sku):
        return self._stock.get(sku, 0)

    def snapshot(self):
        return dict(self._stock)

    async def reserve(self, sku, qty):
        """Take `qty` of `sku` if there is enough. Returns True or False."""
        if self._lock is None:
            return await self._reserve(sku, qty)
        async with self._lock:                               # one task at a time between the read and the write
            return await self._reserve(sku, qty)

    async def _reserve(self, sku, qty):
        have = self._stock.get(sku, 0)
        await asyncio.sleep(0)                               # a pretend database call: OTHER TASKS RUN HERE
        if have < qty:
            return False
        self._stock[sku] = self._stock.get(sku, 0) - qty     # write the CHANGE, not `have - qty`, so a release in between is never overwritten
        return True

    def release(self, sku, qty):
        self._stock[sku] = self._stock.get(sku, 0) + qty

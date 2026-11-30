stock = {"MS-2": 1}                       # one mouse left


def sell_unsafe(who):
    if stock["MS-2"] >= 1:                # checked...
        who.append("checked")
        return lambda: stock.__setitem__("MS-2", stock["MS-2"] - 1)       # ...but only taken later
    return None


a, b = [], []
take_a = sell_unsafe(a)                   # two customers check before either one takes
take_b = sell_unsafe(b)
for take in (take_a, take_b):
    if take:
        take()
print("stock after two sales of the last mouse:", stock["MS-2"], "<- negative: sold something we do not have")
print("The check and the taking must happen together, and all-or-nothing, as Catalog.reserve does.")

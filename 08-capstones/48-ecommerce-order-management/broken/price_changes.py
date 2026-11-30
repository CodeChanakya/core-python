catalog = {"MS-2": 2000}
order = {"sku": "MS-2", "qty": 2}                      # keeps only the sku: the price is looked up when needed


def total(order):
    return catalog[order["sku"]] * order["qty"]


print("total when the order was placed:", total(order))
catalog["MS-2"] = 2500                                 # the shop changes its price afterwards
print("total of the same order later  :", total(order), "<- the customer is asked for a different amount")

snapshot = {"sku": "MS-2", "qty": 2, "unit_cents": 2500}
catalog["MS-2"] = 3000
print("with the price copied in       :", snapshot["unit_cents"] * snapshot["qty"], "<- the order keeps its price")

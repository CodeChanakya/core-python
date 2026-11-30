order = {"status": "new"}

order["status"] = "shiped"                             # a typo: nothing complains
order["status"] = "delivered"                          # skipping paid and shipped: nothing complains

print("status is now:", order["status"], "<- an unpaid order is 'delivered'")
print("With an Enum and a table of allowed moves, a typo is an AttributeError and a skipped step is refused.")

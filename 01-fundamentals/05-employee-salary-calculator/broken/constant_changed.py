TAX_PERCENT = 10

def tax(amount):
    return amount * TAX_PERCENT // 100

print("Tax on 1000:", tax(1000))
TAX_PERCENT = 100          # nothing stops this
print("Tax on 1000:", tax(1000))

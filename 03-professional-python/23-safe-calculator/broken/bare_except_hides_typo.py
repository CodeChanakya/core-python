def total_with_gst(price):
    try:
        gst = price * 18 / 100
        return price + gts          # a typo: gts instead of gst
    except:
        return "Something went wrong"

print(total_with_gst(1000))

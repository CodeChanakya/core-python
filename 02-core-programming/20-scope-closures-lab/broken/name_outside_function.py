def total_with_gst(price):
    gst = price * 18 / 100
    return price + gst

print(total_with_gst(1000))
print("GST was", gst)

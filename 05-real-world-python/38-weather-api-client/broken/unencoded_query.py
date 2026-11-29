import urllib.request

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
city = "New York"
try:
    opener.open(f"http://127.0.0.1:9/weather?city={city}", timeout=2)
except Exception as error:
    print(type(error).__name__ + ":", error)
print("Spaces and accents must be encoded first: urllib.parse.urlencode({'city': city}) gives",
      "city=New+York")

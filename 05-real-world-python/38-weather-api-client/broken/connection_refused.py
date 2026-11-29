import socket
import urllib.request
from urllib.error import URLError

# Find a port that nothing is listening on: ask for any free port, then give it back.
probe = socket.socket()
probe.bind(("127.0.0.1", 0))
port = probe.getsockname()[1]
probe.close()

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # no proxy for a local address
try:
    opener.open(f"http://127.0.0.1:{port}/weather", timeout=2)
except URLError as error:
    print("Error type :", type(error).__name__)
    print("Reason type:", type(error.reason).__name__)
    print("Nobody was listening, so the connection was refused.")

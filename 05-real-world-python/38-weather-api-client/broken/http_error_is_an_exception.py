import http.server
import threading
import urllib.request
from urllib.error import HTTPError


class NotFoundHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(404)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, format, *args):
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), NotFoundHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
url = f"http://127.0.0.1:{server.server_address[1]}/missing"

try:
    response = opener.open(url, timeout=2)
    print("Got a response with status", response.status)
except HTTPError as error:
    print("urlopen did not return a response. It raised HTTPError with code", error.code)
    error.close()
server.shutdown()
server.server_close()

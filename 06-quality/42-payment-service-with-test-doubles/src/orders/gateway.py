"""The real payment adapter: a thin layer over HTTP. It holds no business rules, so little needs testing here."""
import json
import urllib.error
import urllib.request

from .errors import GatewayDown, GatewayRejected, PaymentDeclined


class HttpGateway:
    def __init__(self, base_url, api_key, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def charge(self, amount, token, order_id):
        body = json.dumps({"amount": str(amount), "token": token, "order_id": order_id}).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}/charges", data=body, method="POST",
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))["id"]
        except urllib.error.HTTPError as error:                 # HTTPError first: it is a kind of URLError
            if error.code == 402:
                raise PaymentDeclined("card declined") from None
            if error.code >= 500:
                raise GatewayDown(f"payment service answered {error.code}") from None
            raise GatewayRejected(f"payment service rejected the request ({error.code})") from None
        except (urllib.error.URLError, TimeoutError) as error:
            raise GatewayDown(f"payment service unreachable: {error}") from None

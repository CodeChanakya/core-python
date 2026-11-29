import json
import urllib.error
from decimal import Decimal
from unittest.mock import MagicMock, patch

import pytest

from orders.clock import SystemClock
from orders.errors import GatewayDown, GatewayRejected, PaymentDeclined
from orders.gateway import HttpGateway
from orders.mailer import SmtpMailer


def reply(payload):
    """What urlopen returns: something you can use in a `with` block and read from."""
    response = MagicMock()
    response.read.return_value = json.dumps(payload).encode("utf-8")
    response.__enter__.return_value = response
    return response


@pytest.fixture
def gateway():
    return HttpGateway("https://pay.test/", "secret-key", timeout=3)


def test_a_good_charge_returns_the_id(gateway):
    with patch("orders.gateway.urllib.request.urlopen", return_value=reply({"id": "ch_77"})):
        assert gateway.charge(Decimal("19.99"), "tok_1", "o-1") == "ch_77"


def test_the_request_that_is_sent(gateway):
    with patch("orders.gateway.urllib.request.urlopen", return_value=reply({"id": "ch_77"})) as urlopen:
        gateway.charge(Decimal("19.99"), "tok_1", "o-1")
    (request,), options = urlopen.call_args
    assert request.full_url == "https://pay.test/charges"            # the trailing slash was removed
    assert request.get_method() == "POST"
    assert request.get_header("Authorization") == "Bearer secret-key"
    assert json.loads(request.data) == {"amount": "19.99", "token": "tok_1", "order_id": "o-1"}
    assert options == {"timeout": 3}


def http_error(code):
    return urllib.error.HTTPError("https://pay.test/charges", code, "message", None, None)


def test_http_402_is_a_declined_card(gateway):
    with patch("orders.gateway.urllib.request.urlopen", side_effect=http_error(402)), pytest.raises(PaymentDeclined):
        gateway.charge(Decimal("1.00"), "t", "o")


@pytest.mark.parametrize("code", [500, 502, 503, 504])
def test_server_errors_mean_the_service_is_down(gateway, code):
    with patch("orders.gateway.urllib.request.urlopen", side_effect=http_error(code)), \
            pytest.raises(GatewayDown, match=str(code)):
        gateway.charge(Decimal("1.00"), "t", "o")


@pytest.mark.parametrize("code", [400, 401, 404])
def test_other_client_errors_are_our_bug_not_an_outage(gateway, code):
    with patch("orders.gateway.urllib.request.urlopen", side_effect=http_error(code)), \
            pytest.raises(GatewayRejected, match=str(code)):
        gateway.charge(Decimal("1.00"), "t", "o")


@pytest.mark.parametrize("problem", [urllib.error.URLError("no route to host"), TimeoutError("timed out")],
                         ids=["unreachable", "timeout"])
def test_network_problems_mean_the_service_is_down(gateway, problem):
    with patch("orders.gateway.urllib.request.urlopen", side_effect=problem), \
            pytest.raises(GatewayDown, match="unreachable"):
        gateway.charge(Decimal("1.00"), "t", "o")


def test_the_mailer_builds_and_sends_a_message():
    with patch("orders.mailer.smtplib.SMTP") as smtp:
        SmtpMailer("mail.test", 2525, sender="shop@shop.test").send("ana@shop.test", "Hello", "Body text")
    smtp.assert_called_once_with("mail.test", 2525)
    server = smtp.return_value.__enter__.return_value             # the object inside `with smtplib.SMTP(...) as server`
    server.send_message.assert_called_once()
    (message,) = server.send_message.call_args.args
    assert (message["From"], message["To"], message["Subject"]) == ("shop@shop.test", "ana@shop.test", "Hello")
    assert message.get_content().strip() == "Body text"


def test_the_mail_connection_is_closed_even_when_sending_fails():
    with patch("orders.mailer.smtplib.SMTP") as smtp:
        smtp.return_value.__enter__.return_value.send_message.side_effect = OSError("connection lost")
        with pytest.raises(OSError, match="connection lost"):
            SmtpMailer("mail.test").send("a@b.test", "s", "b")
    smtp.return_value.__exit__.assert_called_once()


def test_the_system_clock_gives_an_aware_utc_time():
    now = SystemClock().now()
    assert now.tzinfo is not None
    assert now.utcoffset().total_seconds() == 0

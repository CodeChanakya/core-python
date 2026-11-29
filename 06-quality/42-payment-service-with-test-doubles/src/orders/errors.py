class PaymentDeclined(Exception):
    """The card was refused. Trying again will not help."""


class GatewayDown(Exception):
    """The payment service could not be reached or failed. Trying again may help."""


class GatewayRejected(Exception):
    """The payment service said our request was wrong (a bug on our side, not a reason to retry)."""

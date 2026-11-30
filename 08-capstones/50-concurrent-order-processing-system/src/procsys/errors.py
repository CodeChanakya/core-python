class TemporaryError(Exception):
    """Something that may work if tried again (a timeout, a busy server)."""


class PaymentDeclined(Exception):
    """The card was refused. Trying again will not help."""

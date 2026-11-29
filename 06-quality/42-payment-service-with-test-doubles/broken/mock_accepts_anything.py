from decimal import Decimal
from unittest.mock import Mock, create_autospec


class Gateway:
    def charge(self, amount, token, order_id):
        raise NotImplementedError


loose = Mock()
loose.charge_card(Decimal("1.00"))            # no such method, wrong arguments: a plain Mock allows it
print("plain Mock, wrong method name  : accepted, no error")

strict = create_autospec(Gateway, instance=True)
for label, attempt in [("wrong method name", lambda: strict.charge_card(Decimal("1.00"))),
                       ("wrong arguments  ", lambda: strict.charge(Decimal("1.00")))]:
    try:
        attempt()
    except (AttributeError, TypeError) as error:
        print(f"autospec, {label}: {type(error).__name__}")

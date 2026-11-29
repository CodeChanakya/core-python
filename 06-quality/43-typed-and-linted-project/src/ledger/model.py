"""The data and the rules."""
from dataclasses import dataclass
from datetime import date

from .types import AccountName, Cents


@dataclass(frozen=True, order=True)
class Transaction:
    day: date
    memo: str
    amount: Cents
    source: AccountName
    target: AccountName


class Ledger:
    def __init__(self) -> None:
        self._entries: list[Transaction] = []

    def post(self, entry: Transaction) -> None:
        if entry.amount <= 0:
            raise ValueError("amount must be positive")
        if entry.source == entry.target:
            raise ValueError("source and target must differ")
        self._entries.append(entry)

    @property
    def entries(self) -> tuple[Transaction, ...]:
        """Oldest first. A tuple, so callers cannot change the ledger through it."""
        return tuple(sorted(self._entries))

    def balance(self, account: AccountName) -> Cents:
        total = 0
        for entry in self._entries:
            if entry.target == account:
                total += entry.amount
            if entry.source == account:
                total -= entry.amount
        return Cents(total)

    def balances(self) -> dict[AccountName, Cents]:
        names = {entry.source for entry in self._entries} | {entry.target for entry in self._entries}
        return {name: self.balance(name) for name in sorted(names)}

    def find(self, text: str) -> Transaction | None:
        """The oldest transaction whose memo contains `text`, or None. The return type makes callers check."""
        wanted = text.lower()
        for entry in self.entries:
            if wanted in entry.memo.lower():
                return entry
        return None

    def largest(self, count: int) -> list[Transaction]:
        ranked = sorted(self._entries, key=lambda entry: (-entry.amount, entry.day, entry.memo))
        return ranked[:max(count, 0)]

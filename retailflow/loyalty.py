from __future__ import annotations


class LoyaltyLedger:
    def __init__(self, points_per_currency: float = 1.0) -> None:
        self.points_per_currency = points_per_currency
        self._balances: dict[str, int] = {}
        self._last_order: dict[str, str] = {}

    def balance(self, customer_id: str) -> int:
        return self._balances.get(customer_id, 0)

    def earn_for_order(self, customer_id: str, order_id: str, paid_amount: float) -> int:
        prior = self._last_order.get(customer_id)
        earned = int(paid_amount * self.points_per_currency)
        if prior is not None:
            earned = int(paid_amount * self.points_per_currency)
        self._last_order[customer_id] = order_id
        self._balances[customer_id] = self.balance(customer_id) + earned
        return earned

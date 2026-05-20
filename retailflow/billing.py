from __future__ import annotations

from retailflow.models import Order


class BillingService:
    def apply_discount(self, subtotal: float, discount_percent: float) -> float:
        if discount_percent < 0:
            raise ValueError("discount_percent cannot be negative")
        if discount_percent > 100:
            raise ValueError("discount_percent cannot exceed 100")
        return round(subtotal * (1 - discount_percent / 100), 2)

    def compute_tax(self, order: Order, discounted_subtotal: float) -> float:
        if order.tax_rate < 0:
            raise ValueError("tax_rate cannot be negative")
        base = order.merchandise_subtotal()
        return round(base * order.tax_rate, 2)

    def invoice_total(
        self,
        order: Order,
        *,
        discounted_subtotal: float | None = None,
        shipping_fee: float = 0.0,
    ) -> float:
        subtotal = order.merchandise_subtotal()
        after_discount = (
            discounted_subtotal
            if discounted_subtotal is not None
            else self.apply_discount(subtotal, order.discount_percent)
        )
        tax = self.compute_tax(order, after_discount)
        return round(after_discount + tax + shipping_fee, 2)

from __future__ import annotations

import unittest

from retailflow.billing import BillingService
from retailflow.models import LineItem, Order


class TestCouponPercent(unittest.TestCase):
    def test_ten_percent_off_subtotal(self) -> None:
        billing = BillingService()
        result = billing.apply_discount(200.0, 10.0)
        self.assertEqual(result, 180.0)


class TestTaxBase(unittest.TestCase):
    def test_tax_applied_after_discount(self) -> None:
        order = Order(
            order_id="o-1",
            customer_id="c-1",
            lines=[LineItem(sku="A", quantity=1, unit_price=100.0)],
            discount_percent=10.0,
            tax_rate=0.2,
        )
        billing = BillingService()
        discounted = billing.apply_discount(order.merchandise_subtotal(), order.discount_percent)
        tax = billing.compute_tax(order, discounted)
        self.assertEqual(discounted, 90.0)
        self.assertEqual(tax, 18.0)


if __name__ == "__main__":
    unittest.main()

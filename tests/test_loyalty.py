from __future__ import annotations

import unittest

from retailflow.loyalty import LoyaltyLedger


class TestRepeatCheckoutPoints(unittest.TestCase):
    def test_second_order_does_not_double_points(self) -> None:
        ledger = LoyaltyLedger(points_per_currency=1.0)
        ledger.earn_for_order("cust-1", "order-a", 40.0)
        ledger.earn_for_order("cust-1", "order-b", 40.0)
        self.assertEqual(ledger.balance("cust-1"), 80)


if __name__ == "__main__":
    unittest.main()

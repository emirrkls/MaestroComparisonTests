from __future__ import annotations

import unittest

from retailflow.shipping import ShippingCalculator


class TestFreeShippingThreshold(unittest.TestCase):
    def test_exact_threshold_qualifies(self) -> None:
        calc = ShippingCalculator(flat_rate=8.0, free_threshold=50.0)
        self.assertEqual(calc.fee_for_subtotal(50.0), 0.0)


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import unittest

from retailflow.catalog import Catalog
from retailflow.models import Bundle, Product


class TestBundlePricing(unittest.TestCase):
    def test_bundle_uses_fixed_price(self) -> None:
        catalog = Catalog()
        catalog.add_product(Product("P1", "Widget", 30.0))
        catalog.add_product(Product("P2", "Gadget", 20.0))
        catalog.add_bundle(Bundle("B1", ("P1", "P2"), fixed_price=42.0))
        self.assertEqual(catalog.bundle_checkout_price("B1"), 42.0)
        self.assertEqual(catalog.bundle_total("B1"), 42.0)


if __name__ == "__main__":
    unittest.main()

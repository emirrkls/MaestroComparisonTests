from __future__ import annotations

import unittest

from retailflow.catalog import Catalog
from retailflow.models import Product
from retailflow.orders import OrderService


class TestLineAllocationRounding(unittest.TestCase):
    def test_credit_fully_distributed(self) -> None:
        catalog = Catalog()
        catalog.add_product(Product("A", "A", 33.33))
        catalog.add_product(Product("B", "B", 33.33))
        catalog.add_product(Product("C", "C", 33.34))
        service = OrderService(catalog)
        order = service.create_order("cust-9")
        service.add_line(order, "A", 1)
        service.add_line(order, "B", 1)
        service.add_line(order, "C", 1)
        shares = service.allocate_promotional_credit(order, 10.0)
        self.assertEqual(round(sum(shares), 2), 10.0)
        self.assertEqual(len(shares), 3)


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import unittest

from retailflow.inventory import InventoryService


class TestCancelReleasesStock(unittest.TestCase):
    def test_cancel_makes_units_available_again(self) -> None:
        inv = InventoryService()
        inv.seed("SKU-1", 5)
        reservation = inv.reserve("SKU-1", 2)
        self.assertEqual(inv.available("SKU-1"), 3)
        inv.cancel_reservation(reservation.reservation_id)
        self.assertEqual(inv.available("SKU-1"), 5)


class TestReserveSameSkuTwice(unittest.TestCase):
    def test_two_sequential_reservations_succeed(self) -> None:
        inv = InventoryService()
        inv.seed("SKU-9", 10)
        first = inv.reserve("SKU-9", 2)
        second = inv.reserve("SKU-9", 3)
        self.assertNotEqual(first.reservation_id, second.reservation_id)
        self.assertEqual(inv.available("SKU-9"), 5)


if __name__ == "__main__":
    unittest.main()

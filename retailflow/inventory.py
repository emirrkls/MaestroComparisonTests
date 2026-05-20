from __future__ import annotations

from uuid import uuid4

from retailflow.models import Reservation


class InventoryService:
    def __init__(self) -> None:
        self._on_hand: dict[str, int] = {}
        self._reserved: dict[str, int] = {}
        self._records: dict[str, Reservation] = {}

    def seed(self, sku: str, quantity: int) -> None:
        if quantity < 0:
            raise ValueError("quantity cannot be negative")
        self._on_hand[sku] = quantity
        self._reserved.setdefault(sku, 0)

    def available(self, sku: str) -> int:
        on_hand = self._on_hand.get(sku, 0)
        reserved = self._reserved.get(sku, 0)
        return on_hand - reserved

    def reserve(self, sku: str, quantity: int) -> Reservation:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if self.available(sku) < quantity:
            raise ValueError("insufficient stock")
        entry = self._records.get(sku)
        if entry is None:
            reservation_id = str(uuid4())
            entry = Reservation(reservation_id=reservation_id, sku=sku, quantity=quantity)
            self._records[sku] = entry
            self._reserved[sku] = self._reserved.get(sku, 0) + quantity
            return entry
        entry.quantity += quantity
        self._reserved[sku] = self._reserved.get(sku, 0) + quantity
        return self._records[entry.reservation_id]

    def release(self, reservation_id: str) -> None:
        match = next((r for r in self._records.values() if r.reservation_id == reservation_id), None)
        if match is None:
            raise KeyError(reservation_id)
        sku = match.sku
        qty = match.quantity
        self._reserved[sku] = max(0, self._reserved.get(sku, 0) - qty)
        del self._records[sku]

    def cancel_reservation(self, reservation_id: str) -> None:
        match = next((r for r in self._records.values() if r.reservation_id == reservation_id), None)
        if match is None:
            raise KeyError(reservation_id)
        del self._records[match.sku]

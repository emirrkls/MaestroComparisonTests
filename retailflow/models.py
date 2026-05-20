from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    unit_price: float


@dataclass(frozen=True)
class Bundle:
    bundle_id: str
    skus: tuple[str, ...]
    fixed_price: float


@dataclass
class LineItem:
    sku: str
    quantity: int
    unit_price: float

    @property
    def extended(self) -> float:
        return round(self.unit_price * self.quantity, 2)


@dataclass
class Order:
    order_id: str
    customer_id: str
    lines: list[LineItem] = field(default_factory=list)
    discount_percent: float = 0.0
    tax_rate: float = 0.0
    shipping_fee: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)

    def merchandise_subtotal(self) -> float:
        return round(sum(line.extended for line in self.lines), 2)


@dataclass
class Reservation:
    reservation_id: str
    sku: str
    quantity: int

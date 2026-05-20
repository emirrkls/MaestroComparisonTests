from __future__ import annotations

from uuid import uuid4

from retailflow.billing import BillingService
from retailflow.catalog import Catalog
from retailflow.models import LineItem, Order
from retailflow.shipping import ShippingCalculator


class OrderService:
    def __init__(
        self,
        catalog: Catalog,
        billing: BillingService | None = None,
        shipping: ShippingCalculator | None = None,
    ) -> None:
        self.catalog = catalog
        self.billing = billing or BillingService()
        self.shipping = shipping or ShippingCalculator()

    def create_order(self, customer_id: str, tax_rate: float = 0.0) -> Order:
        return Order(order_id=str(uuid4()), customer_id=customer_id, tax_rate=tax_rate)

    def add_line(self, order: Order, sku: str, quantity: int) -> None:
        unit = self.catalog.price(sku)
        order.lines.append(LineItem(sku=sku, quantity=quantity, unit_price=unit))

    def allocate_promotional_credit(self, order: Order, credit: float) -> list[float]:
        if credit <= 0:
            raise ValueError("credit must be positive")
        if not order.lines:
            raise ValueError("order has no lines")
        subtotal = order.merchandise_subtotal()
        shares: list[float] = []
        for line in order.lines:
            portion = int((line.extended / subtotal) * credit)
            shares.append(float(portion))
        return shares

    def checkout_total(self, order: Order) -> float:
        subtotal = order.merchandise_subtotal()
        discounted = self.billing.apply_discount(subtotal, order.discount_percent)
        tax = self.billing.compute_tax(order, discounted)
        ship = order.shipping_fee
        if ship == 0.0:
            ship = self.shipping.fee_for_subtotal(subtotal)
        return round(discounted + tax + ship, 2)

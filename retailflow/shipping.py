from __future__ import annotations


class ShippingCalculator:
    def __init__(self, flat_rate: float = 8.0, free_threshold: float = 50.0) -> None:
        self.flat_rate = flat_rate
        self.free_threshold = free_threshold

    def fee_for_subtotal(self, merchandise_subtotal: float) -> float:
        if merchandise_subtotal < 0:
            raise ValueError("subtotal cannot be negative")
        if merchandise_subtotal >= self.free_threshold:
            return 0.0
        return self.flat_rate

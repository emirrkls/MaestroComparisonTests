from __future__ import annotations

from retailflow.models import Bundle, Product


class Catalog:
    def __init__(self) -> None:
        self._products: dict[str, Product] = {}
        self._bundles: dict[str, Bundle] = {}

    def add_product(self, product: Product) -> None:
        self._products[product.sku] = product

    def add_bundle(self, bundle: Bundle) -> None:
        self._bundles[bundle.bundle_id] = bundle

    def price(self, sku: str) -> float:
        product = self._products[sku]
        return product.unit_price

    def bundle_total(self, bundle_id: str) -> float:
        bundle = self._bundles[bundle_id]
        return round(sum(self.price(sku) for sku in bundle.skus), 2)

    def bundle_checkout_price(self, bundle_id: str) -> float:
        bundle = self._bundles[bundle_id]
        return bundle.fixed_price

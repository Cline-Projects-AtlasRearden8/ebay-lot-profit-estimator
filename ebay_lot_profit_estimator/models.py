"""Data models for eBay bundle profit calculations."""

from __future__ import annotations

from typing import List


class ShippingTier:
    """Represents a shipping tier with flat rate and per-item surcharge."""

    def __init__(self, name: str, flat_rate: float, per_item_surcharge: float):
        self.name = name
        self.flat_rate = flat_rate
        self.per_item_surcharge = per_item_surcharge

    def total_cost(self, quantity: int) -> float:
        """Total shipping cost for given quantity."""
        return self.flat_rate + self.per_item_surcharge * quantity


class BundleConfig:
    """Configuration for a multi-item eBay bundle."""

    def __init__(
        self,
        item_names: List[str],
        quantities: List[int],
        base_price_per_item: float,
        shipping_tiers: List[ShippingTier],
        promoted_listing_fee_pct: float,
        packaging_cost_per_item: float,
    ):
        self.item_names = item_names
        self.quantities = quantities
        self.base_price_per_item = base_price_per_item
        self.shipping_tiers = shipping_tiers
        self.promoted_listing_fee_pct = promoted_listing_fee_pct
        self.packaging_cost_per_item = packaging_cost_per_item
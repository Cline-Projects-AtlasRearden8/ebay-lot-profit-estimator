"""Profit calculation logic for multi-item eBay bundle listings."""

from __future__ import annotations

from dataclasses import dataclass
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


@dataclass
class BundleConfig:
    """Configuration for a multi-item eBay bundle."""

    item_names: List[str]
    quantities: List[int]
    base_price_per_item: float
    shipping_tiers: List[ShippingTier]
    promoted_listing_fee_pct: float  # 0.0 to 1.0
    packaging_cost_per_item: float


def calculate_shipping_cost(tier: ShippingTier, quantity: int) -> float:
    """Calculate total shipping cost for a given tier and quantity.

    Returns: flat_rate + (per_item_surcharge * quantity)
    """
    return tier.flat_rate + tier.per_item_surcharge * quantity


def calculate_promoted_listing_fee(base_total: float, fee_pct: float) -> float:
    """Calculate promoted listing fee as a percentage of the base total."""
    return base_total * fee_pct


def calculate_packaging_cost(packaging_cost_per_item: float, quantity: int) -> float:
    """Total packaging cost for the bundle."""
    return packaging_cost_per_item * quantity


def calculate_bundle_profit(config: BundleConfig, quantity: int) -> dict:
    """Calculate profit for a bundle of a given quantity of items.

    Returns dict with profit breakdown.
    """
    # Total revenue: base price * quantity
    revenue = config.base_price_per_item * quantity

    # Shipping cost for the selected tier
    # Use the first tier that matches or the first tier generally
    # For simplicity, calculate using the first tier; the caller can iterate
    tier = config.shipping_tiers[0] if config.shipping_tiers else ShippingTier(
        name="standard", flat_rate=0.0, per_item_surcharge=0.0
    )
    shipping_cost = calculate_shipping_cost(tier, quantity)

    # Promoted listing fee
    promoted_fee = calculate_promoted_listing_fee(revenue, config.promoted_listing_fee_pct)

    # Packaging cost
    packaging_cost = calculate_packaging_cost(config.packaging_cost_per_item, quantity)

    # Gross profit (revenue - all costs)
    gross_profit = revenue - shipping_cost - promoted_fee - packaging_cost

    # Per-item profit
    per_item_profit = gross_profit / quantity if quantity > 0 else 0.0

    return {
        "quantity": quantity,
        "revenue": round(revenue, 2),
        "shipping_cost": round(shipping_cost, 2),
        "promoted_listing_fee": round(promoted_fee, 2),
        "packaging_cost": round(packaging_cost, 2),
        "gross_profit": round(gross_profit, 2),
        "per_item_profit": round(per_item_profit, 2),
    }


def generate_profit_table(config: BundleConfig, quantities: List[int]) -> List[dict]:
    """Generate a profit table for multiple quantities."""
    return [calculate_bundle_profit(config, q) for q in quantities]
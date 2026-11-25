"""pytest tests for the eBay Lot Profit Estimator calculator."""

from __future__ import annotations

from ebay_lot_profit_estimator.calculator import (
    BundleConfig,
    ShippingTier,
    calculate_bundle_profit,
    generate_profit_table,
)


def test_shipping_tier_calculation():
    """Test that shipping cost is flat_rate + per_item_surcharge * quantity."""
    tier = ShippingTier(name="standard", flat_rate=3.99, per_item_surcharge=1.50)
    assert tier.total_cost(1) == 5.49
    assert tier.total_cost(3) == 8.49
    assert tier.total_cost(5) == 11.49


def test_bundle_profit_basic():
    """Test basic profit calculation with default shipping tier."""
    config = BundleConfig(
        item_names=["widget"],
        quantities=[1],
        base_price_per_item=20.0,
        shipping_tiers=[ShippingTier(name="standard", flat_rate=3.99, per_item_surcharge=1.50)],
        promoted_listing_fee_pct=0.05,
        packaging_cost_per_item=2.00,
    )
    result = calculate_bundle_profit(config, 1)
    assert result["quantity"] == 1
    assert result["revenue"] == 20.0
    assert result["shipping_cost"] == 5.49
    assert result["promoted_listing_fee"] == 1.0  # 20.0 * 0.05
    assert result["packaging_cost"] == 2.00
    assert result["gross_profit"] == 20.0 - 5.49 - 1.0 - 2.0  # 11.51
    assert result["per_item_profit"] == 11.51


def test_bundle_profit_multiple_quantities():
    """Test profit calculation with multiple quantities."""
    config = BundleConfig(
        item_names=["widget"],
        quantities=[1, 2, 3],
        base_price_per_item=20.0,
        shipping_tiers=[ShippingTier(name="standard", flat_rate=3.99, per_item_surcharge=1.50)],
        promoted_listing_fee_pct=0.05,
        packaging_cost_per_item=2.00,
    )
    results = generate_profit_table(config, [1, 2, 3])
    assert len(results) == 3
    assert results[0]["quantity"] == 1
    assert results[1]["quantity"] == 2
    assert results[2]["quantity"] == 3

    # Qty 2: revenue=40, shipping=3.99+1.50*2=6.99, promoted=2.0, packaging=4.0, gross=40-6.99-2.0-4.0=27.01
    assert results[1]["revenue"] == 40.0
    assert results[1]["shipping_cost"] == 6.99
    assert results[1]["gross_profit"] == 27.01


def test_profit_table_with_varying_quantities():
    """Test profit table generation with varied quantities."""
    config = BundleConfig(
        item_names=["widget"],
        quantities=[1],
        base_price_per_item=15.0,
        shipping_tiers=[ShippingTier(name="standard", flat_rate=0.0, per_item_surcharge=0.0)],
        promoted_listing_fee_pct=0.0,
        packaging_cost_per_item=0.0,
    )
    results = generate_profit_table(config, [1, 2, 5, 10])
    assert len(results) == 4
    assert results[0]["per_item_profit"] == 15.0  # 15 - 0 - 0 - 0
    assert results[3]["per_item_profit"] == 15.0  # 15 - 0 - 0 - 0
    assert results[0]["revenue"] == 15.0
    assert results[3]["revenue"] == 150.0
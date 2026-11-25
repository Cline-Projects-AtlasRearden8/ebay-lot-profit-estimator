"""CLI entry point for the eBay Lot Profit Estimator."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List

from .calculator import BundleConfig, ShippingTier, generate_profit_table


def parse_args(argv=None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Calculate multi-item eBay bundle profits across shipping tiers, "
        "promoted listing fees, and packaging costs."
    )
    parser.add_argument(
        "--item-names",
        nargs="+",
        default=[],
        help="Names of items in the bundle (space-separated)",
    )
    parser.add_argument(
        "--quantities",
        nargs="+",
        type=int,
        default=[],
        help="Quantities per item (space-separated, must match item-names count)",
    )
    parser.add_argument(
        "--base-price",
        type=float,
        required=True,
        help="Base price per item (e.g., 15.99)",
    )
    parser.add_argument(
        "--promoted-fee",
        type=float,
        default=0.0,
        help="Promoted listing fee percentage (0-100, e.g., 5 for 5 percent)",
    )
    parser.add_argument(
        "--packaging-cost",
        type=float,
        default=0.0,
        help="Packaging cost per item (e.g., 1.50)",
    )
    parser.add_argument(
        "--shipping-tier",
        nargs="+",
        action="append",
        default=[],
        help="Shipping tier: NAME FLAT_RATE PER_ITEM_SURCHARGE (repeatable)",
    )
    parser.add_argument(
        "--quantities-table",
        nargs="+",
        type=int,
        default=[],
        help="Quantities to generate table for (e.g., 1 2 3 5)",
    )
    parser.add_argument(
        "--output",
        choices=["csv", "json"],
        default="csv",
        help="Output format (csv or json, default: csv)",
    )
    parser.add_argument(
        "--filename",
        default="profit_table",
        help="Output filename base (default: profit_table)",
    )
    return parser.parse_args(argv)


def build_config_from_args(args) -> BundleConfig:
    """Build a BundleConfig from parsed CLI arguments."""

    # Parse shipping tiers
    shipping_tiers: List[ShippingTier] = []
    for tier_args in args.shipping_tier:
        if len(tier_args) >= 3:
            name = tier_args[0]
            flat_rate = float(tier_args[1])
            per_item_surcharge = float(tier_args[2])
            shipping_tiers.append(
                ShippingTier(name=name, flat_rate=flat_rate, per_item_surcharge=per_item_surcharge)
            )

    # If no shipping tiers provided, use a default
    if not shipping_tiers:
        shipping_tiers = [
            ShippingTier(name="standard", flat_rate=0.0, per_item_surcharge=0.0),
            ShippingTier(name="expedited", flat_rate=5.99, per_item_surcharge=1.50),
            ShippingTier(name="overnight", flat_rate=12.99, per_item_surcharge=3.00),
        ]

    # Build item names and quantities
    item_names = args.item_names if args.item_names else ["item"]
    quantities = args.quantities if args.quantities else [1]

    # Ensure quantities match item names count
    if len(quantities) != len(item_names) and not args.quantities:
        # Pad with 1s if missing
        quantities = quantities + [1] * (len(item_names) - len(quantities))

    config = BundleConfig(
        item_names=item_names,
        quantities=quantities,
        base_price_per_item=args.base_price,
        shipping_tiers=shipping_tiers,
        promoted_listing_fee_pct=args.promoted_fee / 100.0 if args.promoted_fee else 0.0,
        packaging_cost_per_item=args.packaging_cost,
    )
    return config


def output_csv(results: List[dict], filename: str) -> None:
    """Write profit results to a CSV file."""
    import csv

    # Ensure we have fieldnames
    fieldnames = [
        "quantity",
        "revenue",
        "shipping_cost",
        "promoted_listing_fee",
        "packaging_cost",
        "gross_profit",
        "per_item_profit",
    ]

    # Actually generate a proper filename
    output_filename = f"{filename}.csv"

    with open(output_filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"CSV output written to: {output_filename}")


def output_json(results: List[dict], filename: str) -> None:
    """Write profit results to a JSON file."""
    output_filename = f"{filename}.json"

    with open(output_filename, "w") as f:
        json.dump(results, f, indent=2)

    print(f"JSON output written to: {output_filename}")


def main(argv=None) -> int:
    """Main CLI entry point. Returns exit code."""
    args = parse_args(argv)

    config = build_config_from_args(args)

    # Determine which quantities to use
    if args.quantities_table:
        quantities = args.quantities_table
    elif config.quantities:
        quantities = config.quantities
    else:
        quantities = [1, 2, 3, 5]  # default table quantities

    results = generate_profit_table(config, quantities)

    # Output results
    filename = args.filename

    if args.output == "csv":
        output_csv(results, filename)
    else:
        output_json(results, filename)

    # Also print a summary to stdout
    print(f"\n{'='*60}")
    print(f"eBay Bundle Profit Summary")
    print(f"{'='*60}")
    print(f"{'Qty':>6} {'Revenue':>10} {'Shipping':>10} {'Promoted':>10} {'Packaging':>10} {'Profit':>10} {'/item':>10}")
    print(f"{'-'*60}")
    for r in results:
        print(
            f"{r['quantity']:>6} "
            f"${r['revenue']:>9.2f} "
            f"${r['shipping_cost']:>9.2f} "
            f"${r['promoted_listing_fee']:>9.2f} "
            f"${r['packaging_cost']:>9.2f} "
            f"${r['gross_profit']:>9.2f} "
            f"${r['per_item_profit']:>9.2f}"
        )
    print(f"{'='*60}\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
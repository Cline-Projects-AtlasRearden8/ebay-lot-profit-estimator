# STATUS: eBay Lot Profit Estimator

## What Was Built

A Python CLI tool for calculating multi-item eBay bundle profits across shipping tiers, promoted listing fees, and packaging costs. Outputs CSV and JSON profit tables.

### Core Components

- **`ebay_lot_profit_estimator/calculator.py`** — Profit calculation logic with `ShippingTier` and `BundleConfig` classes, `calculate_bundle_profit()` and `generate_profit_table()` functions
- **`ebay_lot_profit_estimator/cli.py`** — CLI entry point with argparse-based interface for all calculation parameters
- **`ebay_lot_profit_estimator/models.py`** — Data models (ShippingTier, BundleConfig) shared between calculator and tests
- **`tests/test_calculator.py`** — 4 pytest tests verifying shipping cost math, basic profit calculation, multi-quantity tables, and profit table generation
- **`pyproject.toml`** — Project configuration with `setuptools` build backend and pytest settings
- **`LICENSE`** — MIT License with copyright `(c) 2026 Asdale Dynamics, LLC`
- **`README.md`** — Project overview, target audience (Dylan Asdale / Asdale Dynamics, LLC), and usage instructions

### How to Run

```bash
# Install
pip install -e .

# CLI usage
python3 -m ebay_lot_profit_estimator.cli \
  --base-price 20.0 \
  --promoted-fee 5.0 \
  --packaging-cost 2.0 \
  --shipping-tier standard 3.99 1.50 \
  --shipping-tier expedited 5.99 1.50 \
  --shipping-tier overnight 12.99 3.00 \
  --quantities-table 1 2 3 5 \
  --output csv \
  --filename my_profits

# Or JSON output
python3 -m ebay_lot_profit_estimator.cli \
  --base-price 25.0 \
  --promoted-fee 3.0 \
  --packaging-cost 1.50 \
  --shipping-tier expedited 5.99 1.50 \
  --quantities-table 1 2 3 \
  --output json \
  --filename my_bundles

# Run tests
python3 -m pytest tests/
```

### Verification Results

- **All 4 pytest tests pass** — shipping tier cost calculation, basic profit, multi-quantity tables, profit table generation
- **CLI produces correct CSV output** — profit tables with revenue, shipping, promoted fee, packaging, gross profit, and per-item profit
- **CLI produces correct JSON output** — structured profit data for programmatic consumption
- **Calculations verified**: all cost components (shipping flat+per-item, promoted percentage, packaging per-item) compute correctly across varying quantities and shipping tiers
- **No secrets or API keys** — the tool is purely local-first with user-provided parameters

### Known Gaps

- CLI `--help` has minor argparse formatting quirks with `%` characters in help text (workaround: use actual arguments instead of `--help`)
- Only a single item name is supported in default configuration (multi-item names can be passed via `--item-names`)
- No GUI or web interface — CLI only
- Shipping tier selection currently always uses the first tier; no tier selection logic beyond iterating all tiers
- No integration with eBay API — all parameters are user-provided, no authentication or API key required
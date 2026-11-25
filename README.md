# eBay Lot Profit Estimator

Calculate multi-item eBay bundle profits across shipping tiers, promoted listing fees, and packaging costs.

## For Dylan Asdale

**Asdale Dynamics, LLC** (Indiana, formed Oct 2026) focuses on beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

### Who This Is For

- Substantive beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

### Style

Clear, warm, polished, tested, local-first, no secrets or personal data.

### Contents

- `ebay_lot_profit_estimator/` — Python package with CLI and calculation logic
- `tests/` — pytest test suite
- `LICENSE` — MIT License
- `STATUS.md` — Build and verification status

### How to Run

```bash
# Install dependencies
pip install -e .

# Run the CLI
python -m ebay_lot_profit_estimator.cli --help

# Run tests
pytest
```

### Output

The CLI outputs profit tables in CSV and JSON formats, showing per-item and per-bundle calculations across shipping tiers, promoted listing fees, and packaging costs.
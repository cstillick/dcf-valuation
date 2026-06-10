# DCF Valuation Model

A discounted cash flow valuation engine: projects free cash flows from a base year and growth path, discounts them at WACC, adds a Gordon-growth terminal value, subtracts net debt to reach equity value, and divides by shares for an implied price. Tests verify discounting monotonicity and the WACC > terminal-growth guard.

## Run

```bash
python3 -m src.main   # demo
python3 -m pytest -q  # tests
```

## Status

Scaffold with a working core implementation and smoke tests. Stdlib-only so it runs anywhere; extend as desired.

# open-dcf

A lightweight, zero-dependency Python toolkit for auditable Discounted Cash Flow (DCF) valuations.

## Features
- **WACC & Cost of Equity (CAPM)** calculation with input validation.
- **FCFF discounting & Gordon Growth Terminal Value** breakdown.
- **WACC vs. Terminal Growth sensitivity matrix** (safely skips invalid spreads where WACC is less than or equal to terminal growth).
- **Markdown report export** via CLI from a plain JSON assumptions file.

## Quickstart

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux:      source .venv/bin/activate

pip install -e ".[dev]"
pytest
open-dcf examples/sample_company.json
```

To save the report to a file:

```bash
open-dcf examples/sample_company.json --output report.md
```

## Roadmap
- Exit-multiple terminal value cross-check.
- CSV / Excel sensitivity export.
- Support for multi-stage growth assumptions.

## License
MPL-2.0

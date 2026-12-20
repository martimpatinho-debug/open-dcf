import argparse
import json
from pathlib import Path

from open_dcf.models import DCFInputs, WACCInputs
from open_dcf.report import format_markdown_report
from open_dcf.valuation import build_sensitivity_matrix, calculate_wacc, run_dcf


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run an auditable DCF valuation from a JSON assumptions file."
    )
    parser.add_argument("input", type=Path, help="Path to JSON input file")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional path to write the Markdown report",
    )
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    if "wacc" in payload:
        wacc = float(payload["wacc"])
    else:
        wacc = calculate_wacc(WACCInputs(**payload["wacc_inputs"]))

    dcf_inputs = DCFInputs(
        company_name=payload["company_name"],
        projected_fcff=[float(x) for x in payload["projected_fcff"]],
        wacc=wacc,
        terminal_growth_rate=float(payload["terminal_growth_rate"]),
        net_debt=float(payload["net_debt"]),
        shares_outstanding=float(payload["shares_outstanding"]),
        currency=payload.get("currency", "EUR"),
    )

    result = run_dcf(dcf_inputs)
    wacc_grid = [max(0.005, wacc + step) for step in (-0.01, -0.005, 0.0, 0.005, 0.01)]
    growth_grid = [
        max(0.0, dcf_inputs.terminal_growth_rate + step)
        for step in (-0.005, 0.0, 0.005)
    ]
    matrix = build_sensitivity_matrix(dcf_inputs, wacc_grid, growth_grid)
    report = format_markdown_report(result, wacc_grid, growth_grid, matrix)

    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(report)


if __name__ == "__main__":
    main()

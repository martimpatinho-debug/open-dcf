from open_dcf.models import DCFResult


def format_markdown_report(
    result: DCFResult,
    wacc_values: list[float],
    growth_values: list[float],
    matrix: list[list[float | None]],
) -> str:
    lines = [
        f"# DCF Valuation Report — {result.company_name}",
        "",
        "## Core Assumptions",
        f"- **Currency:** {result.currency}",
        f"- **WACC:** {result.wacc * 100:.2f}%",
        f"- **Terminal Growth Rate:** {result.terminal_growth_rate * 100:.2f}%",
        "",
        "## Valuation Summary",
        "| Metric | Value |",
        "|---|---:|",
        f"| PV of Projected FCFF | {result.pv_of_fcff:,.2f} {result.currency} |",
        f"| Terminal Value (undiscounted) | {result.terminal_value:,.2f} {result.currency} |",
        f"| PV of Terminal Value | {result.pv_of_terminal_value:,.2f} {result.currency} |",
        f"| TV % of Enterprise Value | {result.tv_share_of_ev * 100:.1f}% |",
        f"| Enterprise Value | {result.enterprise_value:,.2f} {result.currency} |",
        f"| Equity Value | {result.equity_value:,.2f} {result.currency} |",
        f"| Implied Share Price | {result.implied_share_price:,.2f} {result.currency} |",
        "",
        "## Implied Share Price Sensitivity (WACC vs. Terminal Growth)",
        "",
    ]

    header = "| WACC \\ Growth | " + " | ".join(f"{g * 100:.2f}%" for g in growth_values) + " |"
    separator = "|---" + "|---:" * len(growth_values) + "|"
    lines.extend([header, separator])

    for wacc, row in zip(wacc_values, matrix):
        cells = ["N/A" if price is None else f"{price:,.2f}" for price in row]
        lines.append(f"| **{wacc * 100:.2f}%** | " + " | ".join(cells) + " |")

    return "\n".join(lines)

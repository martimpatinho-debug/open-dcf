from open_dcf.models import DCFInputs, DCFResult, WACCInputs


def calculate_cost_of_equity(inputs: WACCInputs) -> float:
    return inputs.risk_free_rate + inputs.beta * inputs.equity_risk_premium


def calculate_wacc(inputs: WACCInputs) -> float:
    total_capital = inputs.equity_value + inputs.debt_value
    ke = calculate_cost_of_equity(inputs)
    kd_after_tax = inputs.cost_of_debt_pre_tax * (1.0 - inputs.tax_rate)
    equity_weight = inputs.equity_value / total_capital
    debt_weight = inputs.debt_value / total_capital
    return equity_weight * ke + debt_weight * kd_after_tax


def run_dcf(inputs: DCFInputs) -> DCFResult:
    pv_fcff_by_year = [
        fcff / ((1.0 + inputs.wacc) ** year)
        for year, fcff in enumerate(inputs.projected_fcff, start=1)
    ]
    pv_of_fcff = sum(pv_fcff_by_year)

    last_fcff = inputs.projected_fcff[-1]
    horizon = len(inputs.projected_fcff)
    terminal_value = (
        last_fcff * (1.0 + inputs.terminal_growth_rate)
        / (inputs.wacc - inputs.terminal_growth_rate)
    )
    pv_of_terminal_value = terminal_value / ((1.0 + inputs.wacc) ** horizon)

    enterprise_value = pv_of_fcff + pv_of_terminal_value
    equity_value = enterprise_value - inputs.net_debt
    implied_share_price = equity_value / inputs.shares_outstanding
    tv_share_of_ev = (
        pv_of_terminal_value / enterprise_value if enterprise_value != 0 else 0.0
    )

    return DCFResult(
        company_name=inputs.company_name,
        currency=inputs.currency,
        wacc=inputs.wacc,
        terminal_growth_rate=inputs.terminal_growth_rate,
        pv_fcff_by_year=pv_fcff_by_year,
        pv_of_fcff=pv_of_fcff,
        terminal_value=terminal_value,
        pv_of_terminal_value=pv_of_terminal_value,
        enterprise_value=enterprise_value,
        equity_value=equity_value,
        implied_share_price=implied_share_price,
        tv_share_of_ev=tv_share_of_ev,
    )


def build_sensitivity_matrix(
    inputs: DCFInputs,
    wacc_values: list[float],
    growth_values: list[float],
) -> list[list[float | None]]:
    matrix: list[list[float | None]] = []
    for wacc in wacc_values:
        row: list[float | None] = []
        for growth in growth_values:
            if wacc <= growth:
                row.append(None)
                continue
            scenario = DCFInputs(
                company_name=inputs.company_name,
                projected_fcff=inputs.projected_fcff,
                wacc=wacc,
                terminal_growth_rate=growth,
                net_debt=inputs.net_debt,
                shares_outstanding=inputs.shares_outstanding,
                currency=inputs.currency,
            )
            row.append(run_dcf(scenario).implied_share_price)
        matrix.append(row)
    return matrix

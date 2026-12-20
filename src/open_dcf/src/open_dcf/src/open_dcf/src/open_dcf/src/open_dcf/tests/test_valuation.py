import pytest

from open_dcf import DCFInputs, WACCInputs, build_sensitivity_matrix, calculate_wacc, run_dcf


def test_calculate_wacc() -> None:
    inputs = WACCInputs(
        risk_free_rate=0.03,
        equity_risk_premium=0.05,
        beta=1.2,
        cost_of_debt_pre_tax=0.05,
        tax_rate=0.20,
        equity_value=750.0,
        debt_value=250.0,
    )
    assert calculate_wacc(inputs) == pytest.approx(0.0775, rel=1e-6)


def test_run_dcf_basic() -> None:
    inputs = DCFInputs(
        company_name="Test Corp",
        projected_fcff=[100.0, 100.0],
        wacc=0.10,
        terminal_growth_rate=0.02,
        net_debt=50.0,
        shares_outstanding=10.0,
    )
    result = run_dcf(inputs)
    assert result.terminal_value == pytest.approx(1275.0, rel=1e-6)
    assert result.enterprise_value == pytest.approx(1227.272727, rel=1e-6)
    assert result.equity_value == pytest.approx(1177.272727, rel=1e-6)
    assert result.implied_share_price == pytest.approx(117.727273, rel=1e-6)


def test_sensitivity_handles_invalid_spread() -> None:
    inputs = DCFInputs(
        company_name="Test Corp",
        projected_fcff=[100.0, 110.0],
        wacc=0.08,
        terminal_growth_rate=0.02,
        net_debt=0.0,
        shares_outstanding=10.0,
    )
    matrix = build_sensitivity_matrix(inputs, [0.04, 0.08], [0.05, 0.02])
    assert matrix[0][0] is None
    assert matrix[0][1] is not None
    assert matrix[1][0] is not None
    assert matrix[1][1] is not None


def test_invalid_inputs_raise() -> None:
    with pytest.raises(ValueError):
        DCFInputs("Bad", [100.0], wacc=0.02, terminal_growth_rate=0.02, net_debt=0.0, shares_outstanding=10.0)
    with pytest.raises(ValueError):
        DCFInputs("Bad", [100.0], wacc=0.08, terminal_growth_rate=0.02, net_debt=0.0, shares_outstanding=0.0)
    with pytest.raises(ValueError):
        WACCInputs(0.03, 0.05, 1.0, 0.04, tax_rate=1.5, equity_value=100.0, debt_value=50.0)

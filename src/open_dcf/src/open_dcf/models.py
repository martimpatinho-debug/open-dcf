from dataclasses import dataclass


@dataclass(frozen=True)
class WACCInputs:
    risk_free_rate: float
    equity_risk_premium: float
    beta: float
    cost_of_debt_pre_tax: float
    tax_rate: float
    equity_value: float
    debt_value: float

    def __post_init__(self) -> None:
        if self.equity_value < 0 or self.debt_value < 0:
            raise ValueError("Equity and debt values must be non-negative.")
        if self.equity_value + self.debt_value == 0:
            raise ValueError("Total capital (equity + debt) must be greater than zero.")
        if not 0.0 <= self.tax_rate <= 1.0:
            raise ValueError("Tax rate must be between 0 and 1.")


@dataclass(frozen=True)
class DCFInputs:
    company_name: str
    projected_fcff: list[float]
    wacc: float
    terminal_growth_rate: float
    net_debt: float
    shares_outstanding: float
    currency: str = "EUR"

    def __post_init__(self) -> None:
        if not self.projected_fcff:
            raise ValueError("At least one projected FCFF year is required.")
        if self.wacc <= self.terminal_growth_rate:
            raise ValueError("WACC must be strictly greater than terminal growth rate.")
        if self.shares_outstanding <= 0:
            raise ValueError("Shares outstanding must be positive.")


@dataclass(frozen=True)
class DCFResult:
    company_name: str
    currency: str
    wacc: float
    terminal_growth_rate: float
    pv_fcff_by_year: list[float]
    pv_of_fcff: float
    terminal_value: float
    pv_of_terminal_value: float
    enterprise_value: float
    equity_value: float
    implied_share_price: float
    tv_share_of_ev: float

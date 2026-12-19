from typing import Optional

from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total_balance: dict[str, float]  # currency -> amount (net: spendable + liabilities)
    total_balance_primary: float = 0.0  # consolidated in primary currency
    # Spendable cash (non-credit-card accounts + assets), and credit-card
    # liabilities (negative = owed) — split out so the headline shows money on
    # hand with card debt on its own line instead of netted into one figure.
    spendable_balance: dict[str, float] = {}
    spendable_balance_primary: float = 0.0
    liabilities_balance: dict[str, float] = {}
    liabilities_balance_primary: float = 0.0
    balance_date: str  # ISO date string, e.g. "2026-03-02"
    monthly_income: float
    monthly_expenses: float
    monthly_income_primary: float = 0.0
    monthly_expenses_primary: float = 0.0
    accounts_count: int
    pending_categorization: int
    pending_categorization_amount: float
    assets_value: dict[str, float] = {}  # currency -> total asset value
    assets_value_primary: float = 0.0
    primary_currency: str = "USD"
    # Net pending balance from group splits (in primary currency).
    # Negative = the user is a net debtor (others paid for them, debt
    # owed). Positive = the user is a net creditor (paid for others,
    # waiting to be paid back). Computed from group balance lines so
    # it already accounts for any partial settlements.
    pending_shares_net: float = 0.0
    # Reporting-period window actually used (ISO dates, inclusive end). Equals
    # the calendar month unless a pay cycle is configured, in which case it runs
    # payday→payday. ``pay_cycle_start_day`` is null when unset (calendar month).
    period_start: Optional[str] = None
    period_end: Optional[str] = None
    pay_cycle_start_day: Optional[int] = None


class SpendingByCategory(BaseModel):
    category_id: Optional[str]
    category_name: str
    category_icon: str
    category_color: str
    total: float
    percentage: float


class MonthlyTrend(BaseModel):
    month: str  # "2026-01"
    income: float
    expenses: float


class DailyBalance(BaseModel):
    day: int  # 1-based position within the period (not day-of-month)
    date: Optional[str] = None  # ISO date of this point; used for drilldowns
    balance: Optional[float]  # None for future days beyond cutoff


class BalanceHistory(BaseModel):
    current: list[DailyBalance]
    previous: list[DailyBalance]


class ProjectedTransaction(BaseModel):
    recurring_id: str
    description: str
    amount: float
    amount_primary: Optional[float] = None
    currency: str
    type: str  # debit, credit
    date: str  # YYYY-MM-DD
    category_id: Optional[str]
    category_name: Optional[str]
    category_icon: Optional[str]
    category_color: Optional[str] = None

"""Salary rules for one employee. All amounts are whole rupees."""

# Constants. Python does not stop you changing them, so the convention is
# CAPITAL_LETTERS: "this is a setting, not something that varies".
HRA_PERCENT = 40         # house rent allowance, as a percentage of basic pay
PF_PERCENT = 12          # provident fund deduction, as a percentage of basic pay
TAX_FREE_LIMIT = 50_000  # gross pay up to this amount pays no tax (underscores help reading)
TAX_PERCENT = 10         # tax on the part of gross pay above the limit


def hra(basic):
    """House rent allowance: a share of basic pay."""
    return basic * HRA_PERCENT // 100


def provident_fund(basic):
    """Provident fund deduction: a share of basic pay."""
    return basic * PF_PERCENT // 100


def gross_pay(basic, bonus=0):
    """Basic pay plus allowance plus any bonus."""
    return basic + hra(basic) + bonus


def tax(gross):
    """Tax on the part of gross pay above the tax-free limit. Never negative."""
    taxable = max(gross - TAX_FREE_LIMIT, 0)
    return taxable * TAX_PERCENT // 100


def net_pay(basic, bonus=0):
    """What reaches the bank account: gross pay minus provident fund and tax."""
    gross = gross_pay(basic, bonus)
    return gross - provident_fund(basic) - tax(gross)

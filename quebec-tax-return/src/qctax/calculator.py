from __future__ import annotations
from .models import Taxpayer, TaxResult
from .params import load_params


def progressive_tax(income: float, brackets: list) -> float:
    """brackets: [[upper_limit_or_None, rate], ...] in ascending order."""
    tax, lower = 0.0, 0.0
    for upper, rate in brackets:
        top = income if upper is None else min(income, upper)
        if top > lower:
            tax += (top - lower) * rate
        if upper is None or income <= upper:
            break
        lower = upper
    return tax


def _r(x: float) -> float:
    return round(x + 1e-9, 2)


def compute_return(tp: Taxpayer, params: dict | None = None) -> TaxResult:
    p = params or load_params(tp.tax_year)
    fed, qc = p["federal"], p["quebec"]
    ti = tp.taxable_income
    warnings = [
        "Estimate only: omits QPP/EI/QPIP credits, family credits, solidarity credit, "
        "AMT, capital gains and many other items.",
    ]

    # Federal
    fed_basic = progressive_tax(ti, fed["brackets"])
    fed_credit_amt = fed["basic_personal_amount"] + tp.federal_credit_amounts
    fed_credits = fed_credit_amt * fed["credit_rate"]
    fed_after_credits = max(0.0, fed_basic - fed_credits)
    abatement = fed_after_credits * fed["quebec_abatement_rate"]
    federal_tax = fed_after_credits - abatement

    # Quebec
    qc_before = progressive_tax(ti, qc["brackets"])
    qc_credit_amt = qc["basic_personal_amount"] + tp.quebec_credit_amounts
    qc_credits = qc_credit_amt * qc["credit_rate"]
    quebec_tax = max(0.0, qc_before - qc_credits)

    total = federal_tax + quebec_tax
    withheld = tp.tax_withheld_federal + tp.tax_withheld_quebec
    return TaxResult(
        tax_year=tp.tax_year,
        taxable_income=_r(ti),
        federal_basic_tax=_r(fed_basic),
        federal_credits=_r(fed_credits),
        quebec_abatement=_r(abatement),
        federal_tax=_r(federal_tax),
        quebec_tax_before_credits=_r(qc_before),
        quebec_credits=_r(qc_credits),
        quebec_tax=_r(quebec_tax),
        total_tax=_r(total),
        total_withheld=_r(withheld),
        balance=_r(total - withheld),
        warnings=warnings,
    )

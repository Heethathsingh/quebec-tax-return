from __future__ import annotations
from dataclasses import dataclass, field, asdict


@dataclass
class Taxpayer:
    tax_year: int
    employment_income: float = 0.0
    self_employment_income: float = 0.0
    other_income: float = 0.0
    rrsp_deduction: float = 0.0
    other_deductions: float = 0.0
    # Extra non-refundable credit amounts (e.g. tuition, donations base) - amounts, not tax
    federal_credit_amounts: float = 0.0
    quebec_credit_amounts: float = 0.0
    tax_withheld_federal: float = 0.0
    tax_withheld_quebec: float = 0.0

    @property
    def total_income(self) -> float:
        return self.employment_income + self.self_employment_income + self.other_income

    @property
    def taxable_income(self) -> float:
        return max(0.0, self.total_income - self.rrsp_deduction - self.other_deductions)


@dataclass
class TaxResult:
    tax_year: int
    taxable_income: float
    federal_basic_tax: float
    federal_credits: float
    quebec_abatement: float
    federal_tax: float
    quebec_tax_before_credits: float
    quebec_credits: float
    quebec_tax: float
    total_tax: float
    total_withheld: float
    balance: float  # positive = owing, negative = refund
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

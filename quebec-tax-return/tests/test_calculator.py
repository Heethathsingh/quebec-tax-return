import pytest
from qctax import Taxpayer, compute_return
from qctax.calculator import progressive_tax

B = [[10000, 0.10], [20000, 0.20], [None, 0.30]]


def test_progressive_tax():
    assert progressive_tax(0, B) == 0
    assert progressive_tax(10000, B) == 1000
    assert progressive_tax(25000, B) == pytest.approx(1000 + 2000 + 1500)


def test_zero_income_no_tax():
    r = compute_return(Taxpayer(tax_year=2025))
    assert r.total_tax == 0


def test_refund_when_overwithheld():
    r = compute_return(Taxpayer(tax_year=2025, employment_income=30000,
                                tax_withheld_federal=5000, tax_withheld_quebec=5000))
    assert r.balance < 0


def test_unknown_year():
    with pytest.raises(ValueError):
        compute_return(Taxpayer(tax_year=1999))

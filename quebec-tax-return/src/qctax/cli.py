from __future__ import annotations
import argparse, json, sys
from .calculator import compute_return
from .models import Taxpayer


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Estimate Quebec personal income tax")
    ap.add_argument("input", help="JSON file with taxpayer data")
    ap.add_argument("--json", action="store_true", help="print raw JSON")
    args = ap.parse_args(argv)

    with open(args.input) as f:
        tp = Taxpayer(**json.load(f))
    res = compute_return(tp)

    if args.json:
        print(json.dumps(res.to_dict(), indent=2))
        return 0

    print(f"Tax year {res.tax_year}  |  Taxable income: ${res.taxable_income:,.2f}")
    print(f"  Federal tax (after Quebec abatement): ${res.federal_tax:,.2f}")
    print(f"  Quebec tax:                           ${res.quebec_tax:,.2f}")
    print(f"  Total tax:                            ${res.total_tax:,.2f}")
    print(f"  Already withheld:                     ${res.total_withheld:,.2f}")
    label = "BALANCE OWING" if res.balance > 0 else "REFUND"
    print(f"  {label}: ${abs(res.balance):,.2f}")
    for w in res.warnings:
        print(f"\n! {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

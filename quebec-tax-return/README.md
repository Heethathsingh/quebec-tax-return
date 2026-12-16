# qctax – Quebec personal tax return estimator

Python tool that estimates federal + Quebec personal income tax for Quebec residents.
Tax rules live in `src/qctax/data/<year>.json`, so supporting a new year means adding one file.

> **Disclaimer:** educational estimator, not tax advice and not a filing tool.
> Verify all figures with the Canada Revenue Agency and Revenu Québec.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e . pytest
qctax examples/sample.json
pytest
```

## Roadmap
- [ ] QPP / EI / QPIP contributions and credits
- [ ] Family, age, and Quebec solidarity credits
- [ ] Capital gains, dividends, rental income
- [ ] Tuition, donations, medical expenses
- [ ] Slips import (RL-1, T4) from JSON/CSV
- [ ] Web UI (FastAPI / Streamlit) and PDF summary
- [ ] Privacy: keep all data local, never commit real taxpayer data

## Layout
```
src/qctax/   calculator, models, CLI, yearly parameter files
tests/       pytest suite
examples/    sample input
```

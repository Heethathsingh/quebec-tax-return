"""Load year-specific tax parameters from JSON so rates are data, not code."""
from __future__ import annotations
import json
from importlib import resources


def load_params(year: int) -> dict:
    try:
        text = resources.files("qctax.data").joinpath(f"{year}.json").read_text()
    except FileNotFoundError as e:
        raise ValueError(
            f"No parameters for {year}. Add src/qctax/data/{year}.json "
            "using official CRA / Revenu Québec figures."
        ) from e
    return json.loads(text)

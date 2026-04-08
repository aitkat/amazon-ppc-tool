from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


REQUIRED_COLUMNS = {
    "search_term": {"search term", "impressions", "clicks", "spend", "orders", "sales"},
    "campaign": {"campaign", "impressions", "clicks", "spend", "orders", "sales"},
    "advertised_product": {"asin", "impressions", "clicks", "spend", "orders", "sales"},
    "economics": {"asin", "selling price", "landed cogs", "amazon fees", "target acos", "goal type"},
}


@dataclass
class ValidationResult:
    ok: bool
    missing_columns: list[str]


def validate_columns(df: pd.DataFrame, report_type: str) -> ValidationResult:
    expected = REQUIRED_COLUMNS.get(report_type, set())
    lower_cols = {c.lower().strip() for c in df.columns}
    missing = sorted(expected - lower_cols)
    return ValidationResult(ok=not missing, missing_columns=missing)

from __future__ import annotations

import pandas as pd

from amazon_ppc_tool.core.utils import normalize_text


NUMERIC_COLS = ["impressions", "clicks", "spend", "orders", "sales", "budget"]


def normalize_dataframe(df: pd.DataFrame, report_type: str) -> pd.DataFrame:
    clean = df.copy()
    clean.columns = [c.lower().strip() for c in clean.columns]

    rename_map = {
        "customer search term": "search term",
        "campaign name": "campaign",
        "7 day total orders (#)": "orders",
        "7 day total sales": "sales",
        "cost": "spend",
    }
    clean = clean.rename(columns=rename_map)

    for col in NUMERIC_COLS:
        if col in clean.columns:
            clean[col] = pd.to_numeric(clean[col], errors="coerce").fillna(0)

    if "search term" in clean.columns:
        clean["search term"] = clean["search term"].fillna("").map(normalize_text)

    if report_type == "economics":
        clean["asin"] = clean["asin"].astype(str).str.strip().str.upper()
        clean["goal type"] = clean["goal type"].astype(str).str.lower().str.strip()

    return clean

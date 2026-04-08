from __future__ import annotations

from typing import Any

import pandas as pd

from amazon_ppc_tool.core.utils import safe_div


def add_rate_metrics(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ctr"] = out.apply(lambda r: safe_div(r.get("clicks", 0), r.get("impressions", 0)), axis=1)
    out["cpc"] = out.apply(lambda r: safe_div(r.get("spend", 0), r.get("clicks", 0)), axis=1)
    out["cvr"] = out.apply(lambda r: safe_div(r.get("orders", 0), r.get("clicks", 0)), axis=1)
    out["acos"] = out.apply(lambda r: safe_div(r.get("spend", 0), r.get("sales", 0)), axis=1)
    out["roas"] = out.apply(lambda r: safe_div(r.get("sales", 0), r.get("spend", 0)), axis=1)
    return out


def summarize_account(df: pd.DataFrame) -> dict[str, Any]:
    totals = df[["impressions", "clicks", "spend", "orders", "sales"]].sum(numeric_only=True).to_dict()
    wrapped = add_rate_metrics(pd.DataFrame([totals])).iloc[0].to_dict()
    return wrapped

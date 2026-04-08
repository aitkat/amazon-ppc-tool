from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.analytics.metrics import add_rate_metrics
from amazon_ppc_tool.analytics.profitability import calculate_profitability
from amazon_ppc_tool.core.db import SessionLocal


def render_asin_page() -> None:
    st.header("ASIN Detail")
    with SessionLocal() as db:
        econ_df = pd.read_sql(text("SELECT * FROM asin_economics"), db.connection())
        perf_df = pd.read_sql(text("SELECT * FROM advertised_product_performance"), db.connection())
    if econ_df.empty:
        st.info("Upload product economics first.")
        return

    asin = st.selectbox("Select ASIN", sorted(econ_df["asin"].dropna().unique().tolist()))
    econ = econ_df[econ_df["asin"] == asin].iloc[0]
    asin_perf = perf_df[perf_df["asin"] == asin]
    asin_perf = add_rate_metrics(pd.DataFrame([asin_perf[["impressions", "clicks", "spend", "orders", "sales"]].sum()]))
    cvr = float(asin_perf.iloc[0]["cvr"]) if not asin_perf.empty else 0.0
    profit = calculate_profitability(econ["selling_price"], econ["landed_cogs"], econ["amazon_fees"], econ.get("target_margin", 0.0), econ["target_acos"], cvr)

    st.subheader("Economics")
    st.json({
        "break_even_acos": round(profit.break_even_acos, 4),
        "target_acos": round(profit.target_acos, 4),
        "estimated_profit_per_order": round(profit.estimated_profit_per_order, 2),
        "allowable_cpc_estimate": round(profit.allowable_cpc_estimate, 2),
    })

    st.subheader("ASIN performance summary")
    st.dataframe(asin_perf, use_container_width=True)

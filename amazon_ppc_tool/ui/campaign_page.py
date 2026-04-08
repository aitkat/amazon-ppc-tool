from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.analytics.metrics import add_rate_metrics
from amazon_ppc_tool.core.db import SessionLocal


def render_campaign_page() -> None:
    st.header("Campaign Detail")
    with SessionLocal() as db:
        camp_df = pd.read_sql(text("SELECT * FROM campaign_performance"), db.connection())
        st_df = pd.read_sql(text("SELECT * FROM search_term_performance"), db.connection())

    if camp_df.empty:
        st.info("Upload campaign report first.")
        return

    campaign = st.selectbox("Select campaign", sorted(camp_df["campaign_name"].dropna().unique().tolist()))
    camp_slice = add_rate_metrics(camp_df[camp_df["campaign_name"] == campaign])

    st.subheader("Budget / spend / sales / ACOS")
    st.dataframe(camp_slice[["campaign_name", "budget", "spend", "sales", "acos", "roas"]], use_container_width=True)

    terms = add_rate_metrics(st_df[st_df["campaign_name"] == campaign]).sort_values("spend", ascending=False)
    st.subheader("Top search terms")
    st.dataframe(terms[["search_term", "clicks", "spend", "orders", "sales", "acos"]].head(25), use_container_width=True)

    low_ctr = terms[terms["ctr"] < 0.002]
    if not low_ctr.empty:
        st.warning("Structure warning: low CTR terms detected. Review relevance and listing alignment.")

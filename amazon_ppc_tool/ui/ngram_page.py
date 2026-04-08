from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.analytics.ngrams import aggregate_ngrams, ladder_view
from amazon_ppc_tool.core.config import AppConfig
from amazon_ppc_tool.core.db import SessionLocal


def render_ngram_page() -> None:
    st.header("N-Gram Analysis")
    with SessionLocal() as db:
        st_df = pd.read_sql(text("SELECT * FROM search_term_performance"), db.connection())
    if st_df.empty:
        st.info("Upload search term report first.")
        return

    cfg = AppConfig()
    max_n = 3 if cfg.enable_3gram else 2
    asin_filter = st.selectbox("ASIN filter", ["All"] + sorted([x for x in st_df["asin"].dropna().unique().tolist()]))
    camp_filter = st.selectbox("Campaign filter", ["All"] + sorted([x for x in st_df["campaign_name"].dropna().unique().tolist()]))

    work = st_df.copy()
    if asin_filter != "All":
        work = work[work["asin"] == asin_filter]
    if camp_filter != "All":
        work = work[work["campaign_name"] == camp_filter]

    ng = aggregate_ngrams(work, max_n=max_n)
    ng = ng[(ng["clicks"] >= cfg.ngram_min_clicks) & (ng["parent_terms"] >= cfg.ngram_min_distinct_terms)]

    st.subheader("Top wasteful n-grams")
    st.dataframe(ng[ng["label"] == "Waste"].head(25), use_container_width=True)

    st.subheader("Top profitable n-grams")
    st.dataframe(ng[ng["label"] == "Winner"].head(25), use_container_width=True)

    st.subheader("Mixed signal n-grams")
    st.dataframe(ng[ng["label"] == "Mixed"].head(25), use_container_width=True)

    st.subheader("Laddering view")
    seed = st.text_input("Enter a 1-gram seed")
    if seed:
        st.dataframe(ladder_view(ng, seed), use_container_width=True)

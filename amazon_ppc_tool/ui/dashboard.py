from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.analytics.metrics import summarize_account
from amazon_ppc_tool.core.db import SessionLocal


def render_dashboard() -> None:
    st.header("Home Dashboard")
    with SessionLocal() as db:
        st_df = pd.read_sql(text("SELECT * FROM search_term_performance"), db.connection())
        rec_df = pd.read_sql(text("SELECT * FROM recommendations ORDER BY created_at DESC LIMIT 10"), db.connection())
        task_df = pd.read_sql(text("SELECT * FROM tasks ORDER BY due_date ASC LIMIT 10"), db.connection())
        upload_df = pd.read_sql(text("SELECT * FROM uploads ORDER BY created_at DESC LIMIT 5"), db.connection())

    if st_df.empty:
        st.info("No performance data yet. Go to Upload Center.")
        return

    summary = summarize_account(st_df)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Spend", f"${summary['spend']:.2f}")
    c2.metric("Sales", f"${summary['sales']:.2f}")
    c3.metric("ACOS", f"{summary['acos']:.2%}")
    c4.metric("ROAS", f"{summary['roas']:.2f}")

    st.subheader("Top Waste Items")
    waste = rec_df[rec_df["recommendation_type"].isin(["Add negative exact", "Add negative phrase", "Lower bid", "Pause target"])].head(5)
    st.dataframe(waste[["title", "confidence", "evidence_source", "status"]], use_container_width=True)

    st.subheader("Top Opportunity Items")
    opp = rec_df[rec_df["recommendation_type"].isin(["Promote search term to exact", "Raise bid", "Increase budget"])].head(5)
    st.dataframe(opp[["title", "confidence", "evidence_source", "status"]], use_container_width=True)

    st.subheader("Due Tasks")
    st.dataframe(task_df[["title", "cadence", "due_date", "status"]], use_container_width=True)

    st.subheader("Latest Uploads")
    st.dataframe(upload_df[["filename", "report_type", "status", "row_count", "created_at"]], use_container_width=True)

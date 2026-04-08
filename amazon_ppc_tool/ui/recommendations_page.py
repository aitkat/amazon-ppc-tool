from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.core.config import AppConfig
from amazon_ppc_tool.core.db import SessionLocal
from amazon_ppc_tool.services.recommendation_service import refresh_recommendations
from amazon_ppc_tool.services.review_service import apply_recommendation_action


def render_recommendations_page() -> None:
    st.header("Recommendations")
    if st.button("Regenerate recommendations"):
        count = refresh_recommendations(AppConfig())
        st.success(f"Generated {count} recommendations")

    with SessionLocal() as db:
        rec_df = pd.read_sql(text("SELECT * FROM recommendations ORDER BY created_at DESC"), db.connection())

    if rec_df.empty:
        st.info("No recommendations available yet.")
        return

    st.dataframe(rec_df[["id", "title", "recommendation_type", "confidence", "evidence_source", "status"]], use_container_width=True)

    st.subheader("Review workflow")
    rec_id = st.number_input("Recommendation ID", min_value=1, step=1)
    action = st.selectbox("Action", ["accept", "reject", "snooze", "done", "false_positive"])
    note = st.text_input("Note")
    if st.button("Apply action"):
        apply_recommendation_action(int(rec_id), action, note)
        st.success("Action recorded")

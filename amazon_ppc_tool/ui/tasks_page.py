from __future__ import annotations

import pandas as pd
import streamlit as st
from sqlalchemy import text

from amazon_ppc_tool.core.db import SessionLocal
from amazon_ppc_tool.services.task_service import refresh_tasks


def render_tasks_page() -> None:
    st.header("Tasks")
    if st.button("Generate recurring tasks"):
        count = refresh_tasks()
        st.success(f"Generated {count} tasks")

    with SessionLocal() as db:
        task_df = pd.read_sql(text("SELECT * FROM tasks ORDER BY due_date ASC"), db.connection())

    if task_df.empty:
        st.info("No tasks generated yet.")
        return

    for cadence in ["daily", "weekly", "monthly", "quarterly"]:
        st.subheader(cadence.title())
        st.dataframe(task_df[task_df["cadence"] == cadence][["id", "title", "due_date", "status"]], use_container_width=True)

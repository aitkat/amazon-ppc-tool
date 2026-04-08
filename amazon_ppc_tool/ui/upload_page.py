from __future__ import annotations

import streamlit as st
import pandas as pd
from sqlalchemy import text

from amazon_ppc_tool.core.db import SessionLocal
from amazon_ppc_tool.ingestion.file_detector import detect_report_type
from amazon_ppc_tool.ingestion.parsers import parse_upload
from amazon_ppc_tool.ingestion.validators import validate_columns
from amazon_ppc_tool.ingestion.normalizers import normalize_dataframe
from amazon_ppc_tool.services.upload_service import process_upload


def render_upload_page() -> None:
    st.header("Upload Center")
    uploaded = st.file_uploader("Upload CSV or XLSX report", type=["csv", "xlsx"])

    if uploaded:
        content = uploaded.getvalue()
        preview_df = parse_upload(uploaded.name, content)
        report_type = detect_report_type(uploaded.name, list(preview_df.columns))
        st.write(f"Detected report type: **{report_type}**")
        validation = validate_columns(preview_df, report_type)
        if validation.ok:
            st.success("Column validation passed")
            st.dataframe(normalize_dataframe(preview_df.head(20), report_type), use_container_width=True)
            if st.button("Ingest file"):
                rtype, msg, count = process_upload(uploaded.name, content)
                if msg == "ok":
                    st.success(f"Ingested {count} rows for {rtype}")
                else:
                    st.error(msg)
        else:
            st.error(f"Missing columns: {validation.missing_columns}")

    with SessionLocal() as db:
        history = pd.read_sql(text("SELECT * FROM uploads ORDER BY created_at DESC LIMIT 20"), db.connection())
    st.subheader("Upload history")
    st.dataframe(history, use_container_width=True)

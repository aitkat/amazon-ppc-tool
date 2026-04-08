from __future__ import annotations

import streamlit as st

from core.db import init_db
from ui.asin_page import render_asin_page
from ui.campaign_page import render_campaign_page
from ui.dashboard import render_dashboard
from ui.ngram_page import render_ngram_page
from ui.recommendations_page import render_recommendations_page
from ui.tasks_page import render_tasks_page
from ui.upload_page import render_upload_page


PAGES = {
    "Home Dashboard": render_dashboard,
    "Upload Center": render_upload_page,
    "ASIN Detail": render_asin_page,
    "Campaign Detail": render_campaign_page,
    "Recommendations": render_recommendations_page,
    "Tasks": render_tasks_page,
    "N-Gram": render_ngram_page,
}


def main() -> None:
    st.set_page_config(page_title="Amazon PPC Optimization Tool", layout="wide")
    init_db()
    st.title("Amazon PPC Optimization Tool (V1)")
    choice = st.sidebar.radio("Navigate", list(PAGES.keys()))
    PAGES[choice]()


if __name__ == "__main__":
    main()

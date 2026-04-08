from __future__ import annotations

import pandas as pd
from sqlalchemy import text

from amazon_ppc_tool.analytics.recommendations import generate_search_term_recommendations
from amazon_ppc_tool.core.config import AppConfig
from amazon_ppc_tool.core.db import SessionLocal


def refresh_recommendations(config: AppConfig) -> int:
    with SessionLocal() as db:
        st_df = pd.read_sql(text("SELECT * FROM search_term_performance"), db.connection())
        econ_df = pd.read_sql(text("SELECT asin, target_acos FROM asin_economics"), db.connection())
        asin_target_map = {str(r["asin"]): float(r["target_acos"]) for _, r in econ_df.iterrows()} if not econ_df.empty else {}

        recs = generate_search_term_recommendations(st_df, asin_target_map, config) if not st_df.empty else []
        db.execute(text("DELETE FROM recommendations"))
        for rec in recs:
            db.execute(
                text(
                    """
                    INSERT INTO recommendations
                    (title, recommendation_type, affected_entity, data_summary, why_suggested, confidence, evidence_source, suggested_action, status)
                    VALUES
                    (:title, :recommendation_type, :affected_entity, :data_summary, :why_suggested, :confidence, :evidence_source, :suggested_action, :status)
                    """
                ),
                {**rec, "status": "Open"},
            )
        db.commit()
    return len(recs)

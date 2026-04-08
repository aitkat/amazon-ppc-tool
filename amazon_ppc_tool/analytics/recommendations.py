from __future__ import annotations

from typing import Any

import pandas as pd

from amazon_ppc_tool.core.config import AppConfig
from amazon_ppc_tool.core.utils import contains_protected_term


def _confidence(clicks: float, config: AppConfig) -> str:
    if clicks >= config.high_conf_clicks:
        return "High"
    if clicks >= config.medium_conf_clicks:
        return "Medium"
    return "Low"


def generate_search_term_recommendations(
    search_term_df: pd.DataFrame,
    asin_target_map: dict[str, float],
    config: AppConfig,
) -> list[dict[str, Any]]:
    recs: list[dict[str, Any]] = []

    for _, row in search_term_df.iterrows():
        clicks = float(row.get("clicks", 0))
        spend = float(row.get("spend", 0))
        orders = float(row.get("orders", 0))
        sales = float(row.get("sales", 0))
        term = str(row.get("search term", ""))
        asin = str(row.get("asin", ""))
        acos = spend / sales if sales else 0.0
        target_acos = asin_target_map.get(asin, config.default_target_acos)
        conf = _confidence(clicks, config)

        if (
            clicks >= config.waste_click_threshold
            and spend >= config.waste_spend_threshold
            and orders == 0
        ):
            if contains_protected_term(term, config.protected_terms):
                rec_type = "Keep testing"
                why = "Waste-like behavior, but contains protected/branded term; requires human review."
                action = "Needs human review"
            else:
                rec_type = "Add negative exact"
                why = "High click + spend with zero orders indicates likely waste."
                action = "Review and add negative exact"

            recs.append(
                {
                    "title": f"Waste candidate: {term}",
                    "recommendation_type": rec_type,
                    "affected_entity": term,
                    "data_summary": f"Clicks={clicks}, Spend={spend:.2f}, Orders={orders}",
                    "why_suggested": why,
                    "confidence": conf,
                    "evidence_source": "Direct search-term evidence",
                    "suggested_action": action,
                }
            )

        elif orders >= config.winner_order_threshold and acos <= target_acos:
            recs.append(
                {
                    "title": f"Winner candidate: {term}",
                    "recommendation_type": "Promote search term to exact",
                    "affected_entity": term,
                    "data_summary": f"Orders={orders}, ACOS={acos:.2%}, Target ACOS={target_acos:.2%}",
                    "why_suggested": "Search term is profitable with enough orders.",
                    "confidence": conf,
                    "evidence_source": "Direct search-term evidence",
                    "suggested_action": "Move into exact campaign and consider bid raise",
                }
            )
        elif clicks > 0 and orders == 0:
            recs.append(
                {
                    "title": f"Low-data term: {term}",
                    "recommendation_type": "Keep testing",
                    "affected_entity": term,
                    "data_summary": f"Clicks={clicks}, Orders={orders}",
                    "why_suggested": "Signal is weak; avoid over-reaction.",
                    "confidence": "Low",
                    "evidence_source": "Direct search-term evidence",
                    "suggested_action": "Not enough data",
                }
            )

    return recs

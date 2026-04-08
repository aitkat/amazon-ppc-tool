import pandas as pd

from amazon_ppc_tool.analytics.recommendations import generate_search_term_recommendations
from amazon_ppc_tool.core.config import AppConfig


def test_recommendation_rules():
    df = pd.DataFrame(
        [
            {"search term": "bad term", "asin": "A1", "clicks": 20, "spend": 30, "orders": 0, "sales": 0},
            {"search term": "great term", "asin": "A1", "clicks": 20, "spend": 15, "orders": 3, "sales": 120},
        ]
    )
    recs = generate_search_term_recommendations(df, {"A1": 0.3}, AppConfig())
    types = {r["recommendation_type"] for r in recs}
    assert "Add negative exact" in types
    assert "Promote search term to exact" in types

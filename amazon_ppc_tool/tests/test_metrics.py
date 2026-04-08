import pandas as pd

from amazon_ppc_tool.analytics.metrics import add_rate_metrics
from amazon_ppc_tool.analytics.profitability import calculate_profitability


def test_rate_metrics():
    df = pd.DataFrame([{"impressions": 1000, "clicks": 50, "spend": 25, "orders": 5, "sales": 125}])
    out = add_rate_metrics(df).iloc[0]
    assert round(out["ctr"], 4) == 0.05
    assert round(out["cpc"], 2) == 0.5
    assert round(out["cvr"], 2) == 0.1
    assert round(out["acos"], 2) == 0.2
    assert round(out["roas"], 2) == 5.0


def test_break_even_acos():
    res = calculate_profitability(30.0, 8.0, 7.0, 0.15, 0.3, 0.1)
    assert round(res.break_even_acos, 4) == round((30 - 8 - 7) / 30, 4)
    assert res.allowable_cpc_estimate > 0

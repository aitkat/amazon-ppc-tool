import pandas as pd

from amazon_ppc_tool.analytics.ngrams import aggregate_ngrams, generate_ngrams


def test_generate_ngrams():
    assert generate_ngrams("blue yoga mat", 1) == ["blue", "yoga", "mat"]
    assert generate_ngrams("blue yoga mat", 2) == ["blue yoga", "yoga mat"]


def test_aggregate_ngrams():
    df = pd.DataFrame(
        [
            {"search term": "blue yoga mat", "impressions": 100, "clicks": 10, "spend": 12.5, "orders": 1, "sales": 40},
            {"search term": "blue pilates mat", "impressions": 120, "clicks": 12, "spend": 20.0, "orders": 0, "sales": 0},
        ]
    )
    ng = aggregate_ngrams(df, max_n=2)
    blue = ng[(ng["n"] == 1) & (ng["ngram"] == "blue")].iloc[0]
    assert blue["parent_terms"] == 2
    assert blue["clicks"] == 22

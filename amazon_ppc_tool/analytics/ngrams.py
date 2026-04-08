from __future__ import annotations

from collections import defaultdict
from typing import Any

import pandas as pd

from amazon_ppc_tool.core.utils import normalize_text, safe_div


def generate_ngrams(text: str, n: int) -> list[str]:
    tokens = normalize_text(text).split()
    if len(tokens) < n:
        return []
    return [" ".join(tokens[i : i + n]) for i in range(len(tokens) - n + 1)]


def aggregate_ngrams(search_df: pd.DataFrame, max_n: int = 2) -> pd.DataFrame:
    buckets: dict[tuple[int, str], dict[str, Any]] = defaultdict(lambda: {
        "parent_terms": set(),
        "clicks": 0,
        "spend": 0.0,
        "orders": 0,
        "sales": 0.0,
        "impressions": 0,
        "zero_order_parent_terms": set(),
    })

    for _, row in search_df.iterrows():
        term = str(row.get("search term", ""))
        clicks = int(row.get("clicks", 0))
        spend = float(row.get("spend", 0))
        orders = int(row.get("orders", 0))
        sales = float(row.get("sales", 0))
        impressions = int(row.get("impressions", 0))

        for n in range(1, max_n + 1):
            for ng in set(generate_ngrams(term, n)):
                key = (n, ng)
                bucket = buckets[key]
                bucket["parent_terms"].add(term)
                bucket["clicks"] += clicks
                bucket["spend"] += spend
                bucket["orders"] += orders
                bucket["sales"] += sales
                bucket["impressions"] += impressions
                if orders == 0:
                    bucket["zero_order_parent_terms"].add(term)

    rows = []
    for (n, ng), b in buckets.items():
        acos = safe_div(b["spend"], b["sales"])
        cvr = safe_div(b["orders"], b["clicks"])
        if b["orders"] == 0 and b["clicks"] >= 15:
            label = "Waste"
        elif b["orders"] >= 3 and acos <= 0.3:
            label = "Winner"
        else:
            label = "Mixed"
        rows.append(
            {
                "n": n,
                "ngram": ng,
                "parent_terms": len(b["parent_terms"]),
                "clicks": b["clicks"],
                "spend": b["spend"],
                "orders": b["orders"],
                "sales": b["sales"],
                "weighted_ctr": safe_div(b["clicks"], b["impressions"]),
                "weighted_cpc": safe_div(b["spend"], b["clicks"]),
                "weighted_cvr": cvr,
                "weighted_acos": acos,
                "zero_order_parent_terms": len(b["zero_order_parent_terms"]),
                "label": label,
            }
        )

    return pd.DataFrame(rows).sort_values(["n", "clicks"], ascending=[True, False]) if rows else pd.DataFrame()


def ladder_view(ngram_df: pd.DataFrame, seed_unigram: str) -> pd.DataFrame:
    two_grams = ngram_df[(ngram_df["n"] == 2) & (ngram_df["ngram"].str.contains(seed_unigram, na=False))]
    return two_grams.sort_values("clicks", ascending=False)

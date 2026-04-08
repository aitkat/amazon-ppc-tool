from __future__ import annotations

from pathlib import Path


def detect_report_type(filename: str, columns: list[str]) -> str:
    name = Path(filename).stem.lower()
    cols = {c.lower().strip() for c in columns}

    if "search term" in name or {"search term", "customer search term"} & cols:
        return "search_term"
    if "campaign" in name and "budget" not in name:
        return "campaign"
    if "advertised" in name or {"asin", "sku"}.issubset(cols):
        return "advertised_product"
    if "economics" in name or {"landed cogs", "amazon fees"}.issubset(cols):
        return "economics"
    if "placement" in name:
        return "placement"
    if "budget" in name:
        return "budget"
    return "unknown"

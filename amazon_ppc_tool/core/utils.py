from __future__ import annotations

import re
from typing import Iterable


def safe_div(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0


def normalize_text(value: str) -> str:
    value = (value or "").lower().strip()
    value = re.sub(r"[^\w\s]", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def contains_protected_term(text: str, protected_terms: Iterable[str]) -> bool:
    normalized = normalize_text(text)
    tokens = set(normalized.split())
    protected = {normalize_text(t) for t in protected_terms}
    return bool(tokens & protected)

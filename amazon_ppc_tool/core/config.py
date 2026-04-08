from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class AppConfig:
    waste_click_threshold: int = 12
    waste_spend_threshold: float = 20.0
    winner_order_threshold: int = 2
    default_target_acos: float = 0.30
    high_conf_clicks: int = 30
    medium_conf_clicks: int = 12
    ngram_min_clicks: int = 15
    ngram_min_distinct_terms: int = 3
    enable_3gram: bool = False
    protected_terms: list[str] = field(default_factory=lambda: ["brand", "official", "replacement"])

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


GOAL_TYPE_ACOS_MULTIPLIERS: dict[str, float] = {
    "profit": 1.0,
    "growth": 1.2,
    "launch": 1.3,
    "rank": 1.25,
    "defense": 1.1,
    "liquidation": 1.4,
}


def adjusted_target_acos(base_target: float, goal_type: str) -> float:
    multiplier = GOAL_TYPE_ACOS_MULTIPLIERS.get((goal_type or "profit").lower(), 1.0)
    return base_target * multiplier

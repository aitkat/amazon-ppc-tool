from __future__ import annotations

from dataclasses import dataclass

from amazon_ppc_tool.core.utils import safe_div


@dataclass
class ProfitabilityResult:
    break_even_acos: float
    target_acos: float
    estimated_profit_per_order: float
    allowable_cpc_estimate: float


def calculate_profitability(
    selling_price: float,
    landed_cogs: float,
    amazon_fees: float,
    target_margin: float,
    target_acos: float,
    cvr: float,
) -> ProfitabilityResult:
    gross_profit_before_ads = max(selling_price - landed_cogs - amazon_fees, 0.0)
    break_even_acos = safe_div(gross_profit_before_ads, selling_price)
    target_profit = selling_price * target_margin
    estimated_profit_per_order = gross_profit_before_ads - (selling_price * target_acos)
    allowable_cpc_estimate = max((selling_price * target_acos) * cvr, 0.0)

    if estimated_profit_per_order < target_profit:
        # conservative fallback when margin objective is at risk
        allowable_cpc_estimate *= 0.8

    return ProfitabilityResult(
        break_even_acos=break_even_acos,
        target_acos=target_acos,
        estimated_profit_per_order=estimated_profit_per_order,
        allowable_cpc_estimate=allowable_cpc_estimate,
    )

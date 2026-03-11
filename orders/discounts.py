"""Программа лояльности: уровень клиента и его скидка."""

from __future__ import annotations

from .models import Customer

TIER_THRESHOLDS: tuple[tuple[str, float], ...] = (
    ("platinum", 100_000.0),
    ("gold", 50_000.0),
    ("silver", 10_000.0),
    ("bronze", 0.0),
)

DISCOUNT_RATES: dict[str, float] = {
    "platinum": 0.15,
    "gold": 0.10,
    "silver": 0.05,
    "bronze": 0.0,
}


def resolve_tier(total_spent: float) -> str:
    for tier, threshold in TIER_THRESHOLDS:
        if total_spent >= threshold:
            return tier
    return "unknown"


def discount_for(customer: Customer) -> float:
    tier = resolve_tier(customer.total_spent)
    return DISCOUNT_RATES[tier]

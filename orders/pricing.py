"""Расчёт стоимости заказа."""

from __future__ import annotations

from .models import Order

CURRENCY_PRECISION = 2


def calculate_subtotal(order: Order, currency_rate: float = 1.0) -> float:
    """Сумма заказа до применения скидки, в валюте магазина."""
    total = 0.0
    for item in order.items:
        total += item.price * currency_rate * item.quantity
    return round(total, CURRENCY_PRECISION)


def apply_discount(subtotal: float, discount_rate: float) -> float:
    if not 0.0 <= discount_rate < 1.0:
        raise ValueError(f"некорректная ставка скидки: {discount_rate}")
    return round(subtotal * (1.0 - discount_rate), CURRENCY_PRECISION)

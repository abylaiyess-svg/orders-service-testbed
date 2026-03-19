"""Сценарий оформления заказа."""

from __future__ import annotations

from .discounts import discount_for
from .models import Order
from .notifications import send_confirmation
from .pricing import apply_discount, calculate_subtotal


def place_order(order: Order) -> dict:
    subtotal = calculate_subtotal(order)
    discount_rate = discount_for(order.customer)
    total = apply_discount(subtotal, discount_rate)

    receipts = [send_confirmation(order, channel) for channel in order.customer.channels]

    return {
        "order_id": order.id,
        "customer_id": order.customer.id,
        "subtotal": subtotal,
        "discount_rate": discount_rate,
        "total": total,
        "receipts": receipts,
    }

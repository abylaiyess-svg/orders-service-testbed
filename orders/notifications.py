"""Уведомления о подтверждении заказа."""

from __future__ import annotations

from .models import Order

# Идентификаторы шаблонов заведены в кабинете провайдера рассылок.
TEMPLATES: dict[str, str] = {
    "email": "tpl_order_confirmation_email_v3",
    "push": "tpl_order_confirmation_push_v1",
}


class NotificationTemplateMissing(RuntimeError):
    """Для канала не заведён шаблон уведомления."""


def send_confirmation(order: Order, channel: str) -> dict[str, str]:
    template = TEMPLATES.get(channel)
    if template is None:
        raise NotificationTemplateMissing(
            f"нет шаблона подтверждения для канала {channel!r}; "
            "см. раздел «Открытые вопросы» в README"
        )
    return {
        "order_id": order.id,
        "channel": channel,
        "template": template,
        "recipient": order.customer.email,
    }

"""Доменные модели сервиса заказов."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Customer:
    id: str
    email: str
    total_spent: float
    channels: tuple[str, ...] = ("email",)


@dataclass(frozen=True)
class OrderItem:
    sku: str
    quantity: int
    # Цена приходит из каталога асинхронно: у только что заведённых позиций её ещё нет.
    price: float | None = None


@dataclass(frozen=True)
class Order:
    id: str
    customer: Customer
    items: list[OrderItem] = field(default_factory=list)

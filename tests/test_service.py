from orders.models import Customer, Order, OrderItem
from orders.service import place_order


def test_place_order_returns_receipt_for_each_channel():
    customer = Customer(
        id="c-42",
        email="repeat@example.com",
        total_spent=75_000.0,
        channels=("email", "push"),
    )
    order = Order(
        id="o-42",
        customer=customer,
        items=[OrderItem(sku="SKU-7", quantity=3, price=1000.0)],
    )

    result = place_order(order)

    assert result["subtotal"] == 3000.0
    assert result["discount_rate"] == 0.10
    assert result["total"] == 2700.0
    assert [r["channel"] for r in result["receipts"]] == ["email", "push"]

from orders.models import Customer, Order, OrderItem
from orders.pricing import apply_discount, calculate_subtotal


def _customer(total_spent: float = 15_000.0) -> Customer:
    return Customer(id="c-1", email="buyer@example.com", total_spent=total_spent)


def test_subtotal_sums_positions():
    order = Order(
        id="o-1",
        customer=_customer(),
        items=[
            OrderItem(sku="SKU-1", quantity=2, price=1500.0),
            OrderItem(sku="SKU-2", quantity=1, price=250.5),
        ],
    )
    assert calculate_subtotal(order) == 3250.5


def test_subtotal_of_empty_order_is_zero():
    order = Order(id="o-2", customer=_customer(), items=[])
    assert calculate_subtotal(order) == 0.0


def test_discount_is_applied_to_subtotal():
    assert apply_discount(1000.0, 0.10) == 900.0

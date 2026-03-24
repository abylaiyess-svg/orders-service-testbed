import pytest

from orders.discounts import discount_for, resolve_tier
from orders.models import Customer


@pytest.mark.parametrize(
    ("total_spent", "expected_tier"),
    [
        (120_000.0, "platinum"),
        (75_000.0, "gold"),
        (15_000.0, "silver"),
        (2_400.0, "bronze"),
    ],
)
def test_tier_resolution(total_spent, expected_tier):
    assert resolve_tier(total_spent) == expected_tier


def test_gold_customer_gets_ten_percent():
    customer = Customer(id="c-9", email="gold@example.com", total_spent=75_000.0)
    assert discount_for(customer) == 0.10

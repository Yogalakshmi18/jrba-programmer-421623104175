import pytest
from billing import round_up_kg,chargeable_weight


@pytest.mark.parametrize("weight, expected", [
    (1.2, 2),
    (2.5, 3),
    (3.0, 3),
    (0.4, 1),
    (5.1, 6),
])
def test_round_up_kg(weight, expected):
    assert round_up_kg(weight) == expected

@pytest.mark.parametrize("actual, length, width, height, expected", [
    (2, 50, 40, 30, 12),
    (15, 50, 40, 30, 15),
])
def test_chargeable_weight(actual, length, width, height, expected):
    assert chargeable_weight(actual, length, width, height) == expected
from billing import parse_amount


@pytest.mark.parametrize("amount, expected", [
    ("Rs 1,250", 1250),
    ("Rs 500", 500),
    ("1,250", 1250),
])
def test_parse_amount(amount, expected):
    assert parse_amount(amount) == expected


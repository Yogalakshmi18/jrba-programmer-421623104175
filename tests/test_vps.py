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
from billing import discount_percent


@pytest.mark.parametrize("amount, expected", [
    (20000, 10),
    (25000, 10),
    (5000, 5),
    (10000, 5),
    (4999, 0),
])
def test_discount_percent(amount, expected):
    assert discount_percent(amount) == expected

from billing import add_line


def test_add_line_uses_separate_lists():
    first = add_line("Parcel A", 100)
    second = add_line("Parcel B", 200)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["description"] == "Parcel B"

from billing import invoice_total


def test_invoice_total_includes_first_line():
    lines = [
        {"description": "Parcel A", "amount": 100},
        {"description": "Parcel B", "amount": 200},
    ]

    result = invoice_total(lines)

    assert result["subtotal"] == 300
    assert result["discount"] == 0
    assert result["gst"] == 54
    assert result["total"] == 354


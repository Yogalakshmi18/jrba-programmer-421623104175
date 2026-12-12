import pytest
from billing import round_up_kg


@pytest.mark.parametrize("weight, expected", [
    (1.2, 2),
    (2.5, 3),
    (3.0, 3),
    (0.4, 1),
    (5.1, 6),
])
def test_round_up_kg(weight, expected):
    assert round_up_kg(weight) == expected

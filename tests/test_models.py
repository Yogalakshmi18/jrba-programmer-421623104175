import pytest

from models import (
    StandardParcel,
    ExpressParcel,
    FragileParcel,
    InvalidStatusError,
    Hub,
    make_parcel,
)


def test_standard_parcel_charge():
    p = StandardParcel("VPS1001", "Ganesh Stores", "Madurai", 2.5)
    assert p.billable_kg() == 3
    assert p.charge() == 100


def test_express_parcel_charge():
    p = ExpressParcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8)
    assert p.charge() == 90


def test_fragile_parcel_charge():
    p = FragileParcel("VPS1003", "Arul Pharma", "Karur", 12)
    assert p.charge() == 305


def test_status_progression():
    p = StandardParcel("VPS1004", "A", "B", 2)
    p.advance()
    p.advance()
    p.advance()
    assert p.status == "DELIVERED"


def test_invalid_status_transition():
    p = StandardParcel("VPS1005", "A", "B", 2)
    p.advance()
    p.advance()
    p.advance()

    with pytest.raises(InvalidStatusError):
        p.advance()


def test_mark_returned():
    p = StandardParcel("VPS1006", "A", "B", 2)
    p.advance()
    p.mark_returned()
    assert p.status == "RETURNED"


def test_invalid_return():
    p = StandardParcel("VPS1007", "A", "B", 2)

    with pytest.raises(InvalidStatusError):
        p.mark_returned()


def test_invalid_parcel_id():
    with pytest.raises(ValueError):
        StandardParcel("ABC1001", "A", "B", 2)


def test_empty_sender():
    with pytest.raises(ValueError):
        StandardParcel("VPS1008", " ", "B", 2)


def test_invalid_weight():
    with pytest.raises(ValueError):
        StandardParcel("VPS1009", "A", "B", 35)


def test_factory_function():
    p = make_parcel("VPS1010", "A", "B", 2, " EXPRESS ")
    assert isinstance(p, ExpressParcel)


def test_unknown_service():
    with pytest.raises(ValueError):
        make_parcel("VPS1011", "A", "B", 2, "overnight")


def test_hub_add_and_find():
    h = Hub("Main Hub")
    p = StandardParcel("VPS1012", "A", "Madurai", 2)
    h.add(p)
    assert h.find("VPS1012") is p


def test_duplicate_parcel():
    h = Hub("Main Hub")
    p = StandardParcel("VPS1013", "A", "B", 2)
    h.add(p)

    with pytest.raises(ValueError):
        h.add(p)


def test_destination_search():
    h = Hub("Main Hub")
    p = StandardParcel("VPS1014", "A", "Madurai", 2)
    h.add(p)
    assert len(h.parcels_for("madurai")) == 1


def test_status_count():
    h = Hub("Main Hub")
    p = StandardParcel("VPS1015", "A", "B", 2)
    h.add(p)
    assert h.count_by_status()["BOOKED"] == 1


def test_revenue_excludes_returned_parcels():
    h = Hub("Main Hub")

    p1 = StandardParcel("VPS1016", "A", "B", 2)
    h.add(p1)

    p2 = StandardParcel("VPS1017", "A", "B", 2)
    h.add(p2)
    p2.advance()
    p2.mark_returned()

    assert h.total_revenue() == 80


def test_hub_length_and_iteration():
    h = Hub("Main Hub")
    p1 = StandardParcel("VPS1018", "A", "B", 2)
    p2 = StandardParcel("VPS1019", "A", "C", 2)

    h.add(p1)
    h.add(p2)

    assert len(h) == 2
    assert len(list(h)) == 2


def test_parcel_representation():
    p = StandardParcel("VPS1020", "A", "B", 2)
    assert isinstance(repr(p), str)

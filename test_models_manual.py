
from models import (
    StandardParcel, ExpressParcel, FragileParcel,
    InvalidStatusError, Hub, make_parcel
)

print("--- TASK 2 TESTS ---")

p = StandardParcel("VPS1001", "Ganesh Stores", "Madurai", 2.5)
assert p.billable_kg() == 3
assert p.charge() == 100
print("1. Standard parcel: PASSED")

e = ExpressParcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8)
assert e.charge() == 90
print("2. Express parcel: PASSED")

f = FragileParcel("VPS1003", "Arul Pharma", "Karur", 12)
assert f.charge() == 305
print("3. Fragile parcel: PASSED")

p = StandardParcel("VPS1004", "A", "B", 2)
p.advance()
p.advance()
p.advance()
assert p.status == "DELIVERED"
print("4. Status progression: PASSED")

try:
    p.advance()
    assert False
except InvalidStatusError:
    print("5. Invalid status transition: PASSED")

p = StandardParcel("VPS1005", "A", "B", 2)
p.advance()
p.mark_returned()
assert p.status == "RETURNED"
print("6. Return parcel: PASSED")

try:
    StandardParcel("VPS1006", "A", "B", 2).mark_returned()
    assert False
except InvalidStatusError:
    print("7. Invalid return: PASSED")

try:
    StandardParcel("ABC1001", "A", "B", 2)
    assert False
except ValueError:
    print("8. Invalid ID: PASSED")

try:
    StandardParcel("VPS1007", " ", "B", 2)
    assert False
except ValueError:
    print("9. Empty sender: PASSED")

try:
    StandardParcel("VPS1008", "A", "B", 35)
    assert False
except ValueError:
    print("10. Invalid weight: PASSED")

p = make_parcel("VPS1009", "A", "B", 2, " EXPRESS ")
assert isinstance(p, ExpressParcel)
print("11. Factory function: PASSED")

try:
    make_parcel("VPS1010", "A", "B", 2, "overnight")
    assert False
except ValueError:
    print("12. Unknown service: PASSED")

h = Hub("Main Hub")
p = StandardParcel("VPS1011", "A", "Madurai", 2)
h.add(p)
assert h.find("VPS1011") is p
print("13. Hub add and find: PASSED")

try:
    h.add(p)
    assert False
except ValueError:
    print("14. Duplicate parcel: PASSED")

assert len(h.parcels_for("madurai")) == 1
print("15. Destination search: PASSED")

assert h.count_by_status()["BOOKED"] == 1
print("16. Status count: PASSED")

p2 = StandardParcel("VPS1012", "A", "B", 2)
h.add(p2)
p2.advance()
p2.mark_returned()
assert h.total_revenue() == 80
print("17. Revenue excluding returns: PASSED")

assert len(h) == 2
assert len(list(h)) == 2
print("18. Hub length and iteration: PASSED")

assert isinstance(repr(p), str)
print("19. Object representation: PASSED")

print("--- ALL 19 TASK 2 TESTS PASSED ---")

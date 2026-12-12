
"""Task 2: Object-Oriented Parcel Management System."""

import math
import re


# 1. Custom exception
class InvalidStatusError(Exception):
    """Raised when an invalid parcel status transition is attempted."""
    pass


# 2. Base class
class Parcel:

    VALID_STATUSES = [
        "BOOKED",
        "IN_TRANSIT",
        "OUT_FOR_DELIVERY",
        "DELIVERED",
        "RETURNED"
    ]

    NEXT_STATUS = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED"
    }

    def __init__(self, parcel_id, sender, destination, weight_kg):

        # Validate parcel ID
        if not isinstance(parcel_id, str) or not re.fullmatch(
            r"VPS\d{4}", parcel_id
        ):
            raise ValueError("Invalid parcel ID. Use VPS followed by 4 digits.")

        # Validate sender
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty.")

        # Validate destination
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty.")

        # Validate weight
        if isinstance(weight_kg, bool) or not isinstance(
            weight_kg, (int, float)
        ):
            raise ValueError("Weight must be a number.")

        if (
            not math.isfinite(weight_kg)
            or weight_kg <= 0
            or weight_kg > 30
        ):
            raise ValueError("Weight must be greater than 0 and at most 30 kg.")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = float(weight_kg)

        self.status = "BOOKED"
        self.history = ["BOOKED"]

    # 3. Calculate billable weight
    def billable_kg(self):
        """Round weight up to the next whole kilogram."""
        return max(1, math.ceil(self.weight_kg))

    # Base charge method
    def charge(self):
        raise NotImplementedError("Subclasses must implement charge().")

    # Service property
    @property
    def service(self):
        raise NotImplementedError("Subclasses must define service.")

    # 4. Status progression
    def advance(self):
        """Move parcel to the next delivery status."""

        next_status = self.NEXT_STATUS.get(self.status)

        if next_status is None:
            raise InvalidStatusError(
                f"Cannot advance from {self.status}."
            )

        self.status = next_status
        self.history.append(next_status)

    # Return parcel
    def mark_returned(self):
        """Mark parcel as returned when allowed."""

        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(
                f"Cannot return parcel from {self.status}."
            )

        self.status = "RETURNED"
        self.history.append("RETURNED")

    # 5. Convert object into dictionary
    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    # Object representation
    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"parcel_id={self.parcel_id!r}, "
            f"sender={self.sender!r}, "
            f"destination={self.destination!r}, "
            f"weight_kg={self.weight_kg!r}, "
            f"status={self.status!r})"
        )


# 6. Standard parcel
class StandardParcel(Parcel):

    @property
    def service(self):
        return "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


# 7. Express parcel
class ExpressParcel(Parcel):

    @property
    def service(self):
        return "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


# 8. Fragile parcel
class FragileParcel(StandardParcel):

    @property
    def service(self):
        return "fragile"

    def charge(self):
        return super().charge() + 25


# 9. Factory function
def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create parcel object based on service type."""

    service = service.strip().lower() if isinstance(service, str) else ""

    parcel_classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    if service not in parcel_classes:
        raise ValueError(f"Unknown service: {service}")

    parcel_class = parcel_classes[service]

    return parcel_class(
        parcel_id,
        sender,
        destination,
        weight_kg
    )


# 10. Hub class
class Hub:

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Hub name cannot be empty.")

        self.name = name.strip()
        self.parcels = {}

    # Add parcel
    def add(self, parcel):

        if not isinstance(parcel, Parcel):
            raise TypeError("Only Parcel objects can be added.")

        if parcel.parcel_id in self.parcels:
            raise ValueError(
                f"Duplicate parcel id: {parcel.parcel_id}"
            )

        self.parcels[parcel.parcel_id] = parcel

    # Find parcel
    def find(self, parcel_id):
        return self.parcels.get(parcel_id)

    # Find parcels by destination
    def parcels_for(self, destination):

        if not isinstance(destination, str):
            return []

        destination = destination.strip().casefold()

        return [
            parcel
            for parcel in self.parcels.values()
            if parcel.destination.casefold() == destination
        ]

    # Count parcels by status
    def count_by_status(self):

        counts = {
            status: 0
            for status in Parcel.VALID_STATUSES
        }

        for parcel in self.parcels.values():
            counts[parcel.status] += 1

        return counts

    # Calculate revenue excluding returned parcels
    def total_revenue(self):

        return sum(
            parcel.charge()
            for parcel in self.parcels.values()
            if parcel.status != "RETURNED"
        )

    # Number of parcels
    def __len__(self):
        return len(self.parcels)

    # Iterate through parcels
    def __iter__(self):
        return iter(self.parcels.values())

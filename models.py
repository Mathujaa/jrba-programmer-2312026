# AI-assisted (ChatGPT)
import math
import re


class InvalidStatusError(Exception):
    """Raised when a parcel status change is invalid."""
    pass


class Parcel:
    """Represent a parcel with common details and validation."""

    def __init__(self, parcel_id, sender, destination, weight_kg):

        if not isinstance(parcel_id, str) or not re.fullmatch(
            r"VPS[0-9]{4}", parcel_id
        ):
            raise ValueError("Invalid parcel ID")

        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Invalid sender")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Invalid destination")

        if isinstance(weight_kg, bool) or not isinstance(
            weight_kg, (int, float)
        ):
            raise ValueError("Weight must be a number")

        if not (0 < weight_kg <= 30):
            raise ValueError("Weight must be greater than 0 and at most 30")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return the rounded-up billable weight."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Calculate the charge in the subclass."""
        raise NotImplementedError("Subclasses must implement charge()")

    # AI-assisted (ChatGPT)
    def advance(self):
        """Move the parcel to the next delivery status."""
        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED",
        }

        if self.status not in transitions:
            raise InvalidStatusError(
                f"Cannot advance from {self.status}"
            )

        self.status = transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark an eligible parcel as returned."""
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(
                f"Cannot return from {self.status}"
            )

        self.status = "RETURNED"
        self.history.append(self.status)

    # AI-assisted (ChatGPT)
    def to_dict(self):
        """Return parcel details as a dictionary."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        """Return a readable parcel representation."""
        return (
            f"{type(self).__name__}("
            f"{self.parcel_id!r}, {self.destination!r}, "
            f"{self.weight_kg} kg, {self.status})"
        )


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


# AI-assisted (ChatGPT)
def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create a parcel based on the requested service."""
    services = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    if not isinstance(service, str):
        raise ValueError(f"Unknown service: {service}")

    service_name = service.strip().lower()

    if service_name not in services:
        raise ValueError(f"Unknown service: {service}")

    parcel_class = services[service_name]

    return parcel_class(parcel_id, sender, destination, weight_kg)
# AI-assisted (ChatGPT)
class Hub:
    """Manage parcels stored at a courier hub."""

    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        """Add a parcel while preventing duplicate IDs."""
        if parcel.parcel_id in self.parcels:
            raise ValueError(
                f"Duplicate parcel id: {parcel.parcel_id}"
            )
        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        """Return the matching parcel or None."""
        return self.parcels.get(parcel_id)

    def parcels_for(self, destination):
        """Return matching parcels in insertion order."""
        return [
            p for p in self.parcels.values()
            if p.destination == destination
        ]

    def count_by_status(self):
        """Count parcels according to their current status."""
        counts = {}

        for parcel in self.parcels.values():
            status = parcel.status
            counts[status] = counts.get(status, 0) + 1

        return counts

    def total_revenue(self):
        """Calculate revenue excluding returned parcels."""
        return sum(
            p.charge() for p in self.parcels.values()
            if p.status != "RETURNED"
        )

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())
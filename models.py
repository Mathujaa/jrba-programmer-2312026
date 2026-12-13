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
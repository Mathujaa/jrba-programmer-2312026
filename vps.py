# AI-assisted (ChatGPT)
import csv
from models import Hub, make_parcel


def load_bookings(path):
    """Load valid bookings and collect rejected rows."""
    hub = Hub("Vaigai Parcel Service")
    rejected = []

    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            line_no = reader.line_num

            if not row or (len(row) == 1 and not row[0].strip()):
                continue

            cleaned = [value.strip() for value in row]

            if len(cleaned) != 5:
                rejected.append({
                    "line": line_no,
                    "reason": "Expected 5 fields"
                })
                continue

            parcel_id, sender, destination, weight, service = cleaned

            try:
                weight = float(weight)
                parcel = make_parcel(
                    parcel_id, sender, destination, weight, service
                )
                hub.add(parcel)

            except ValueError as exc:
                rejected.append({
                    "line": line_no,
                    "reason": str(exc)
                })

    return hub, rejected
    
# AI-assisted (ChatGPT)
import csv
from models import Hub, make_parcel
import argparse
import sys
from collections import Counter
import json
from pathlib import Path
from algorithms import build_graph, shortest_route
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
# AI-assisted (ChatGPT)
def summary_command(path):
    """Display the booking summary."""
    hub, rejected = load_bookings(path)

    counts = Counter(parcel.service for parcel in hub)

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(
        f"By service: express={counts['express']}, "
        f"fragile={counts['fragile']}, "
        f"standard={counts['standard']}"
    )
# AI-assisted (ChatGPT)
def export_command(path, output):
    """Export valid parcels and rejected rows to JSON."""
    hub, rejected = load_bookings(path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(f"Wrote {output} ({len(hub)} parcels)")
# AI-assisted (ChatGPT)
def route_command(start, end, roads):
    """Display the shortest route between two towns."""
    rows = []

    with open(roads, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append((
                row["from"].strip(),
                row["to"].strip(),
                int(row["km"])
            ))

    graph = build_graph(rows)
    distance, path = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(path)} ({distance} km)")
# AI-assisted (ChatGPT)
def main(argv=None):
    """Run the Vaigai Parcel Service CLI."""
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    subparsers = parser.add_subparsers(
        dest="command", required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")
    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads", default="data/roads.csv"
    )

    args = parser.parse_args(argv)
    try:
        if args.command == "summary":
            summary_command(args.bookings)
        elif args.command == "export":
            export_command(args.bookings, args.output)
        elif args.command == "route":
            route_command(args.start, args.end, args.roads)
        return 0

    except FileNotFoundError as exc:
        print(
            f"Error: file not found: {exc.filename}",
            file=sys.stderr
        )
        return 1

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

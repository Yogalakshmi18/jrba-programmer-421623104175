
import argparse
import csv
import json
import sys
from pathlib import Path

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route


def load_bookings(path):
    """Load valid bookings and collect rejected CSV rows."""

    hub = Hub("VPS")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        # Skip the header.
        next(reader, None)

        for row in reader:
            line_number = reader.line_num

            # Ignore completely blank lines.
            if not row or all(not field.strip() for field in row):
                continue

            row = [field.strip() for field in row]

            try:
                if len(row) != 5:
                    raise ValueError("Incorrect number of fields")

                parcel_id, sender, destination, weight, service = row

                if not weight:
                    raise ValueError("Weight is missing")

                try:
                    weight_kg = float(weight)
                except ValueError:
                    raise ValueError("Weight must be numeric")

                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    weight_kg,
                    service
                )

                hub.add(parcel)

            except (ValueError, TypeError) as error:
                rejected.append({
                    "line": line_number,
                    "row": row,
                    "reason": str(error)
                })

    return hub, rejected


def show_summary(hub, rejected):
    """Display the booking summary."""

    service_counts = {
        "express": 0,
        "fragile": 0,
        "standard": 0
    }

    for parcel in hub:
        service_counts[parcel.service] += 1

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(
        "By service: "
        f"express={service_counts['express']}, "
        f"fragile={service_counts['fragile']}, "
        f"standard={service_counts['standard']}"
    )


def export_report(hub, rejected, output_path):
    """Export booking information as JSON."""

    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output_path} ({len(hub)} parcels)")


def load_roads(path):
    """Read road connections from a CSV file."""

    rows = []

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("Roads CSV is empty")

        reader.fieldnames = [
            field.strip() for field in reader.fieldnames
        ]

        for row in reader:
            if not row or not any(row.values()):
                continue

            start = row.get("from", "").strip()
            end = row.get("to", "").strip()
            km = row.get("km", "").strip()

            if not start or not end or not km:
                raise ValueError("Invalid road record")

            rows.append((start, end, float(km)))

    return rows


def show_route(start, end, roads_path):
    """Find and display the shortest route."""

    roads = load_roads(roads_path)
    graph = build_graph(roads)

    distance, path = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
        return

    print("Route: " + " -> ".join(path))
    print(f"Distance: {distance:g} km")


def main():
    parser = argparse.ArgumentParser(
        description="Virtual Parcel Service CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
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
        "--roads",
        default="data/roads.csv"
    )

    args = parser.parse_args()

    try:
        if args.command == "summary":
            hub, rejected = load_bookings(args.bookings)
            show_summary(hub, rejected)

        elif args.command == "export":
            hub, rejected = load_bookings(args.bookings)
            export_report(hub, rejected, args.output)

        elif args.command == "route":
            show_route(args.start, args.end, args.roads)

        return 0

    except FileNotFoundError as error:
        print(
            f"Error: file not found: {error.filename}",
            file=sys.stderr
        )
        return 1

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    except OSError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

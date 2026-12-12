import csv
import json

import pytest

import vps


def create_bookings_file(path):
    rows = [
        ["parcel_id", "sender", "destination", "weight", "service"],
        ["VPS2001", "Ganesh Stores", "Madurai", "2", "standard"],
        ["VPS2002", "Kaveri Textiles", "Chennai", "1", "express"],
        ["BAD2003", "Arul Pharma", "Karur", "invalid", "standard"],
        ["VPS2004", " ", "Madurai", "2", "standard"],
    ]

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    return path


def test_load_bookings_valid_and_rejected_rows(tmp_path):
    file_path = create_bookings_file(tmp_path / "bookings.csv")

    hub, rejected = vps.load_bookings(file_path)

    assert len(hub) == 2
    assert len(rejected) == 2
    assert [item["line"] for item in rejected] == [4, 5]


def test_summary_output(tmp_path, capsys):
    file_path = create_bookings_file(tmp_path / "bookings.csv")
    hub, rejected = vps.load_bookings(file_path)

    vps.show_summary(hub, rejected)

    output = capsys.readouterr().out

    assert "Valid bookings: 2" in output
    assert "Rejected rows: 2" in output
    assert "By service: express=1, fragile=0, standard=1" in output


def test_export_report(tmp_path):
    file_path = create_bookings_file(tmp_path / "bookings.csv")
    hub, rejected = vps.load_bookings(file_path)

    output_file = tmp_path / "reports" / "report.json"
    vps.export_report(hub, rejected, output_file)

    assert output_file.exists()

    with open(output_file, encoding="utf-8") as file:
        report = json.load(file)

    assert report["valid_count"] == 2
    assert len(report["rejected"]) == 2
    assert len(report["parcels"]) == 2
    assert report["total_charge"] == hub.total_revenue()


def test_load_roads(tmp_path):
    roads_file = tmp_path / "roads.csv"
    roads_file.write_text(
        "from,to,km\nA,B,10\nB,C,20\n",
        encoding="utf-8"
    )

    roads = vps.load_roads(roads_file)

    assert roads == [("A", "B", 10.0), ("B", "C", 20.0)]


def test_show_route_shortest_path(tmp_path, capsys):
    roads_file = tmp_path / "roads.csv"
    roads_file.write_text(
        "from,to,km\nA,B,10\nB,C,20\nA,C,50\n",
        encoding="utf-8"
    )

    vps.show_route("A", "C", roads_file)

    output = capsys.readouterr().out

    assert "Route: A -> B -> C" in output
    assert "Distance: 30 km" in output


def test_show_route_when_no_route_exists(tmp_path, capsys):
    roads_file = tmp_path / "roads.csv"
    roads_file.write_text(
        "from,to,km\nA,B,10\nC,D,15\n",
        encoding="utf-8"
    )

    vps.show_route("A", "D", roads_file)

    output = capsys.readouterr().out

    assert "No route from A to D" in output


def test_cli_missing_bookings_file(tmp_path, monkeypatch, capsys):
    missing_file = tmp_path / "missing.csv"

    monkeypatch.setattr(
        "sys.argv",
        ["vps.py", "summary", str(missing_file)]
    )

    result = vps.main()

    captured = capsys.readouterr()

    assert result == 1
    assert "Error: file not found:" in captured.err


def test_cli_unknown_route_town(tmp_path, monkeypatch, capsys):
    roads_file = tmp_path / "roads.csv"
    roads_file.write_text(
        "from,to,km\nA,B,10\n",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        "sys.argv",
        [
            "vps.py", "route", "UnknownTown", "B",
            "--roads", str(roads_file)
        ]
    )

    result = vps.main()

    captured = capsys.readouterr()

    assert result == 1
    assert "Error:" in captured.err
    assert "Traceback" not in captured.err

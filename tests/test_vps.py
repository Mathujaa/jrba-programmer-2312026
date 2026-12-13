import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

# ---- my own tests below ----


# AI-assisted tests: binary_search edge cases
def test_binary_search_empty_list():
    assert algorithms.binary_search([], 10) == -1


def test_binary_search_single_element_found():
    assert algorithms.binary_search([42], 42) == 0


def test_binary_search_single_element_missing():
    assert algorithms.binary_search([42], 7) == -1


def test_binary_search_first_and_last():
    items = [3, 8, 15, 21, 34, 55]
    assert algorithms.binary_search(items, 3) == 0
    assert algorithms.binary_search(items, 55) == 5


def test_binary_search_missing_target():
    items = [3, 8, 15, 21, 34, 55]
    assert algorithms.binary_search(items, 1) == -1
    assert algorithms.binary_search(items, 20) == -1
    assert algorithms.binary_search(items, 99) == -1


def test_binary_search_string_parcel_ids():
    ids = ["VPS1001", "VPS1002", "VPS1005", "VPS1008", "VPS1012"]
    assert algorithms.binary_search(ids, "VPS1001") == 0
    assert algorithms.binary_search(ids, "VPS1008") == 3
    assert algorithms.binary_search(ids, "VPS1003") == -1


# AI-assisted tests: merge_sort
def test_merge_sort_empty_list():
    assert algorithms.merge_sort([]) == []


def test_merge_sort_single_element():
    assert algorithms.merge_sort([42]) == [42]


def test_merge_sort_reverse_sorted():
    assert algorithms.merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_merge_sort_duplicate_numbers():
    assert algorithms.merge_sort([42, 7, 19, 7, 3, 25]) == [3, 7, 7, 19, 25, 42]


def test_merge_sort_original_unchanged_and_new_object():
    original = [42, 7, 19, 7, 3, 25]
    result = algorithms.merge_sort(original)
    assert original == [42, 7, 19, 7, 3, 25]
    assert result is not original


def test_merge_sort_custom_key():
    words = ["banana", "fig", "apple", "kiwi"]
    assert algorithms.merge_sort(words, key=len) == ["fig", "kiwi", "apple", "banana"]


def test_merge_sort_stability_with_equal_destinations():
    parcels = [
        ("VPS1003", "Karur"),
        ("VPS1001", "Madurai"),
        ("VPS1002", "Thanjavur"),
        ("VPS1011", "Madurai"),
        ("VPS1005", "Kumbakonam"),
    ]
    sorted_parcels = algorithms.merge_sort(parcels, key=lambda p: p[1])
    assert sorted_parcels == [
        ("VPS1003", "Karur"),
        ("VPS1005", "Kumbakonam"),
        ("VPS1001", "Madurai"),
        ("VPS1011", "Madurai"),
        ("VPS1002", "Thanjavur"),
    ]


# AI-assisted tests: find_duplicates
def test_find_duplicates_empty():
    assert algorithms.find_duplicates([]) == []


def test_find_duplicates_none():
    assert algorithms.find_duplicates(["VPS1001", "VPS1002", "VPS1003"]) == []


def test_find_duplicates_single():
    assert algorithms.find_duplicates(["VPS1002", "VPS1001", "VPS1002"]) == ["VPS1002"]


def test_find_duplicates_triple_and_unsorted():
    ids = ["VPS1002", "VPS1005", "VPS1002", "VPS1009", "VPS1005", "VPS1002", "VPS1001"]
    assert algorithms.find_duplicates(ids) == ["VPS1002", "VPS1005"]


def test_find_duplicates_original_unchanged():
    ids = ["VPS1005", "VPS1002", "VPS1005"]
    algorithms.find_duplicates(ids)
    assert ids == ["VPS1005", "VPS1002", "VPS1005"]


def test_find_duplicates_boundaries():
    ids = ["VPS9999", "VPS0000", "VPS9999", "VPS0000"]
    assert algorithms.find_duplicates(ids) == ["VPS0000", "VPS9999"]


def test_find_duplicates_nonstandard_short():
    assert algorithms.find_duplicates(["A", "B", "A"]) == ["A"]


def test_find_duplicates_nonstandard_alphanumeric():
    assert algorithms.find_duplicates(["ABC123", "ABC123"]) == ["ABC123"]


def test_find_duplicates_mixed_standard_and_nonstandard():
    ids = ["VPS1005", "ABC123", "VPS1002", "VPS1005", "ABC123", "A", "A"]
    assert algorithms.find_duplicates(ids) == ["A", "ABC123", "VPS1005"]


# AI-assisted tests: top_k_heaviest
def test_top_k_heaviest_official_example():
    parcels = [
        ("VPS1001", 2.5),
        ("VPS1002", 0.8),
        ("VPS1003", 12),
        ("VPS1005", 4.2),
        ("VPS1008", 6.75),
        ("VPS1011", 9.1),
        ("VPS1012", 18.4),
        ("VPS1014", 2),
        ("VPS1016", 5),
        ("VPS1013", 12),
    ]
    assert algorithms.top_k_heaviest(parcels, 3) == ["VPS1012", "VPS1003", "VPS1013"]


def test_top_k_heaviest_zero_k():
    assert algorithms.top_k_heaviest([("VPS1001", 2.5)], 0) == []


def test_top_k_heaviest_negative_k():
    assert algorithms.top_k_heaviest([("VPS1001", 2.5)], -2) == []


def test_top_k_heaviest_empty_list():
    assert algorithms.top_k_heaviest([], 3) == []


def test_top_k_heaviest_k_greater_than_length():
    parcels = [("VPS1001", 2.5), ("VPS1002", 5.0)]
    assert algorithms.top_k_heaviest(parcels, 10) == ["VPS1002", "VPS1001"]


def test_top_k_heaviest_original_unchanged():
    parcels = [("VPS1001", 2.5), ("VPS1002", 5.0)]
    algorithms.top_k_heaviest(parcels, 1)
    assert parcels == [("VPS1001", 2.5), ("VPS1002", 5.0)]


def test_top_k_heaviest_equal_weights_reverse_ids():
    parcels = [("VPS1010", 5.0), ("VPS1002", 5.0), ("VPS1005", 5.0)]
    assert algorithms.top_k_heaviest(parcels, 3) == ["VPS1002", "VPS1005", "VPS1010"]


def test_top_k_heaviest_tie_at_boundary():
    parcels = [("VPS1013", 12), ("VPS1012", 18.4), ("VPS1003", 12)]
    assert algorithms.top_k_heaviest(parcels, 2) == ["VPS1012", "VPS1003"]


# AI-assisted tests: build_graph
def test_build_graph_empty():
    assert algorithms.build_graph([]) == {}


def test_build_graph_single_bidirectional_road():
    graph = algorithms.build_graph([("Tiruchirappalli", "Thanjavur", 58)])
    assert graph == {
        "Tiruchirappalli": {"Thanjavur": 58},
        "Thanjavur": {"Tiruchirappalli": 58},
    }


def test_build_graph_multiple_neighbours():
    rows = [
        ("Tiruchirappalli", "Thanjavur", 58),
        ("Tiruchirappalli", "Karur", 80),
    ]
    graph = algorithms.build_graph(rows)
    assert graph["Tiruchirappalli"] == {"Thanjavur": 58, "Karur": 80}
    assert graph["Thanjavur"] == {"Tiruchirappalli": 58}
    assert graph["Karur"] == {"Tiruchirappalli": 80}


def test_build_graph_disconnected_networks():
    rows = [
        ("A", "B", 10),
        ("C", "D", 20),
    ]
    graph = algorithms.build_graph(rows)
    assert set(graph.keys()) == {"A", "B", "C", "D"}
    assert graph["A"] == {"B": 10}
    assert graph["C"] == {"D": 20}


def test_build_graph_original_unchanged():
    rows = [("A", "B", 10), ("B", "C", 15)]
    algorithms.build_graph(rows)
    assert rows == [("A", "B", 10), ("B", "C", 15)]


def test_build_graph_official_roads_csv():
    import csv

    with open("data/roads.csv", newline="", encoding="utf-8") as f:
        rows = [(r["from"], r["to"], int(r["km"])) for r in csv.DictReader(f)]

    assert len(rows) == 15
    graph = algorithms.build_graph(rows)
    assert len(graph) == 12
    assert sum(len(neighbours) for neighbours in graph.values()) == 30
    assert graph["Tiruchirappalli"]["Thanjavur"] == 58
    assert graph["Dindigul"]["Madurai"] == 65
    assert graph["Ramanathapuram"]["Rameswaram"] == 55


# AI-assisted tests: shortest_route
def _load_official_graph():
    import csv

    with open("data/roads.csv", newline="", encoding="utf-8") as f:
        rows = [(r["from"], r["to"], int(r["km"])) for r in csv.DictReader(f)]
    return algorithms.build_graph(rows)


def test_shortest_route_tiruchirappalli_to_madurai():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Madurai") == (
        165,
        ["Tiruchirappalli", "Dindigul", "Madurai"],
    )


def test_shortest_route_tiruchirappalli_to_kumbakonam():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Kumbakonam") == (
        98,
        ["Tiruchirappalli", "Thanjavur", "Kumbakonam"],
    )


def test_shortest_route_karur_to_kumbakonam():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Karur", "Kumbakonam") == (
        178,
        ["Karur", "Tiruchirappalli", "Thanjavur", "Kumbakonam"],
    )


def test_shortest_route_madurai_to_ariyalur():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Madurai", "Ariyalur") == (
        260,
        ["Madurai", "Dindigul", "Tiruchirappalli", "Perambalur", "Ariyalur"],
    )


def test_shortest_route_disconnected():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Rameswaram") == (None, [])


def test_shortest_route_same_town():
    graph = _load_official_graph()
    assert algorithms.shortest_route(graph, "Madurai", "Madurai") == (0, ["Madurai"])


def test_shortest_route_unknown_start():
    graph = _load_official_graph()
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route(graph, "Trichy", "Madurai")


def test_shortest_route_unknown_end():
    graph = _load_official_graph()
    with pytest.raises(ValueError, match="Unknown town: Atlantis"):
        algorithms.shortest_route(graph, "Madurai", "Atlantis")


def test_shortest_route_same_unknown_town():
    graph = _load_official_graph()
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route(graph, "Trichy", "Trichy")


def test_shortest_route_original_graph_unchanged():
    graph = _load_official_graph()
    snapshot = {k: dict(v) for k, v in graph.items()}
    algorithms.shortest_route(graph, "Tiruchirappalli", "Madurai")
    assert graph == snapshot


def test_shortest_route_indirect_shorter_than_direct():
    graph = algorithms.build_graph([("A", "B", 10), ("A", "C", 2), ("C", "B", 3)])
    assert algorithms.shortest_route(graph, "A", "B") == (5, ["A", "C", "B"])


# AI-assisted tests: Parcel base class validation
def test_parcel_validation_valid_creation_and_stripping():
    p = models.Parcel("VPS1001", "  Sri Ganesh Stores  ", "  Madurai ", 2.5)
    assert p.parcel_id == "VPS1001"
    assert p.sender == "Sri Ganesh Stores"
    assert p.destination == "Madurai"
    assert p.weight_kg == 2.5
    assert p.status == "BOOKED"
    assert p.history == ["BOOKED"]


def test_parcel_validation_invalid_ids():
    for bad_id in ["VP1001", "VPS101", "VPS10001", "VPS10A1", "vps1001", "", 1001]:
        with pytest.raises(ValueError):
            models.Parcel(bad_id, "Sender", "Madurai", 2.0)


def test_parcel_validation_empty_sender_and_destination():
    for bad in ["", "   ", "\t\n"]:
        with pytest.raises(ValueError):
            models.Parcel("VPS1001", bad, "Madurai", 2.0)
        with pytest.raises(ValueError):
            models.Parcel("VPS1001", "Sender", bad, 2.0)


def test_parcel_validation_invalid_weight_types_and_ranges():
    for bad_weight in [True, False, "2.5", 0, -2, 30.1, float("nan"), float("inf"), float("-inf")]:
        with pytest.raises(ValueError):
            models.Parcel("VPS1001", "Sender", "Madurai", bad_weight)


def test_parcel_validation_exact_30_kg_and_billable_rounding():
    assert models.Parcel("VPS1001", "Sender", "Madurai", 30).billable_kg() == 30
    assert models.Parcel("VPS1002", "Sender", "Madurai", 0.4).billable_kg() == 1
    assert models.Parcel("VPS1003", "Sender", "Madurai", 2.5).billable_kg() == 3
    assert models.Parcel("VPS1004", "Sender", "Madurai", 12).billable_kg() == 12


def test_parcel_validation_independent_history_lists():
    p1 = models.Parcel("VPS1001", "Sender A", "Madurai", 2.0)
    p2 = models.Parcel("VPS1002", "Sender B", "Karur", 3.0)
    p1.history.append("IN_TRANSIT")
    assert p1.history == ["BOOKED", "IN_TRANSIT"]
    assert p2.history == ["BOOKED"]


# AI-assisted tests: pricing subclasses
def test_pricing_standard_2_5_kg():
    p = models.StandardParcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5)
    assert p.charge() == 100


def test_pricing_express_0_8_kg():
    p = models.ExpressParcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8)
    assert p.charge() == 90


def test_pricing_fragile_12_kg():
    p = models.FragileParcel("VPS1003", "Arul Pharma", "Karur", 12)
    assert p.charge() == 305


def test_pricing_standard_30_kg():
    p = models.StandardParcel("VPS1007", "Sri Ganesh Stores", "Namakkal", 30)
    assert p.charge() == 640


def test_pricing_fractional_and_whole_weights():
    assert models.StandardParcel("VPS1013", "Thendral Books", "Tiruchirappalli", 0.4).charge() == 60
    assert models.StandardParcel("VPS1014", "Lakshmi Electricals", "Thanjavur", 2).charge() == 80


def test_pricing_inheritance_and_service_attributes():
    s = models.StandardParcel("VPS1001", "Sender", "Madurai", 2.0)
    e = models.ExpressParcel("VPS1002", "Sender", "Madurai", 2.0)
    f = models.FragileParcel("VPS1003", "Sender", "Madurai", 2.0)
    assert isinstance(f, models.StandardParcel)
    assert isinstance(f, models.Parcel)
    assert s.service == "standard"
    assert e.service == "express"
    assert f.service == "fragile"
    assert f.charge() == s.charge() + 25


def test_pricing_subclasses_inherit_validation():
    for cls in (models.StandardParcel, models.ExpressParcel, models.FragileParcel):
        with pytest.raises(ValueError):
            cls("BADID", "Sender", "Madurai", 2.0)
        with pytest.raises(ValueError):
            cls("VPS1001", "Sender", "Madurai", 35)


# AI-assisted tests: parcel status transitions
def test_status_initial_and_full_advance_history():
    p = models.StandardParcel("VPS1001", "Sender", "Madurai", 2.0)
    assert p.status == "BOOKED"
    assert p.history == ["BOOKED"]

    p.advance()
    assert p.status == "IN_TRANSIT"
    p.advance()
    assert p.status == "OUT_FOR_DELIVERY"
    p.advance()
    assert p.status == "DELIVERED"
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]


def test_status_return_from_in_transit_and_out_for_delivery():
    p1 = models.ExpressParcel("VPS1002", "Sender", "Karur", 1.5)
    p1.advance()
    p1.mark_returned()
    assert p1.status == "RETURNED"
    assert p1.history == ["BOOKED", "IN_TRANSIT", "RETURNED"]

    p2 = models.FragileParcel("VPS1003", "Sender", "Karur", 3.0)
    p2.advance()
    p2.advance()
    p2.mark_returned()
    assert p2.status == "RETURNED"
    assert p2.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "RETURNED"]


def test_status_invalid_transitions_raise_and_preserve_state():
    p_booked = models.StandardParcel("VPS1001", "Sender", "Madurai", 2.0)
    with pytest.raises(models.InvalidStatusError):
        p_booked.mark_returned()
    assert p_booked.status == "BOOKED"
    assert p_booked.history == ["BOOKED"]

    p_delivered = models.StandardParcel("VPS1002", "Sender", "Madurai", 2.0)
    p_delivered.advance()
    p_delivered.advance()
    p_delivered.advance()
    with pytest.raises(models.InvalidStatusError):
        p_delivered.advance()
    with pytest.raises(models.InvalidStatusError):
        p_delivered.mark_returned()
    assert p_delivered.status == "DELIVERED"
    assert p_delivered.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]

    p_returned = models.StandardParcel("VPS1003", "Sender", "Madurai", 2.0)
    p_returned.advance()
    p_returned.mark_returned()
    with pytest.raises(models.InvalidStatusError):
        p_returned.advance()
    with pytest.raises(models.InvalidStatusError):
        p_returned.mark_returned()
    assert p_returned.status == "RETURNED"
    assert p_returned.history == ["BOOKED", "IN_TRANSIT", "RETURNED"]


def test_status_all_subclasses_inherit_transitions():
    for cls in (models.StandardParcel, models.ExpressParcel, models.FragileParcel):
        p = cls("VPS1001", "Sender", "Madurai", 2.0)
        p.advance()
        assert p.status == "IN_TRANSIT"
        p.mark_returned()
        assert p.status == "RETURNED"


# AI-assisted tests: make_parcel, to_dict, __repr__
def test_make_parcel_service_types_and_normalization():
    s = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    e = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, " EXPRESS ")
    f = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "FrAgIlE")
    assert isinstance(s, models.StandardParcel)
    assert isinstance(e, models.ExpressParcel)
    assert isinstance(f, models.FragileParcel)
    assert s.charge() == 100
    assert e.charge() == 90
    assert f.charge() == 305


def test_make_parcel_unknown_service_and_invalid_inputs():
    with pytest.raises(ValueError, match="Unknown service: overnight"):
        models.make_parcel("VPS1009", "Arul Pharma", "Ariyalur", 3, "overnight")
    with pytest.raises(ValueError):
        models.make_parcel("BADID", "Sender", "Madurai", 2.0, "standard")
    with pytest.raises(ValueError):
        models.make_parcel("VPS1001", "Sender", "Madurai", -1, "express")


def test_to_dict_keys_and_values():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    d = p.to_dict()
    assert set(d.keys()) == {"parcel_id", "sender", "destination", "service", "weight_kg", "charge"}
    assert d == {
        "parcel_id": "VPS1001",
        "sender": "Sri Ganesh Stores",
        "destination": "Madurai",
        "service": "standard",
        "weight_kg": 2.5,
        "charge": 100,
    }


def test_repr_readable_and_reflects_status():
    p = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "express")
    assert "ExpressParcel" in repr(p)
    assert "VPS1002" in repr(p)
    assert "Thanjavur" in repr(p)
    assert "BOOKED" in repr(p)
    p.advance()
    assert "IN_TRANSIT" in repr(p)


# AI-assisted tests: Hub
def test_hub_empty():
    hub = models.Hub("Tiruchirappalli")
    assert len(hub) == 0
    assert list(hub) == []
    assert hub.find("VPS1001") is None
    assert hub.parcels_for("Madurai") == []
    assert hub.count_by_status() == {}
    assert hub.total_revenue() == 0


def test_hub_official_example_and_returned_revenue():
    hub = models.Hub("Tiruchirappalli")
    p1 = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    p2 = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "express")
    p3 = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "fragile")

    hub.add(p1)
    hub.add(p2)
    hub.add(p3)

    assert len(hub) == 3
    assert hub.total_revenue() == 495
    assert list(hub) == [p1, p2, p3]
    assert hub.find("VPS1002") is p2
    assert hub.find("VPS9999") is None

    p2.advance()
    p2.mark_returned()
    assert hub.total_revenue() == 405
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}


def test_hub_duplicate_rejection_and_destination_order():
    hub = models.Hub("Tiruchirappalli")
    p1 = models.make_parcel("VPS1001", "Sender A", "Madurai", 2.0, "standard")
    p2 = models.make_parcel("VPS1002", "Sender B", "Karur", 1.0, "express")
    p3 = models.make_parcel("VPS1003", "Sender C", "Madurai", 3.0, "fragile")
    hub.add(p1)
    hub.add(p2)
    hub.add(p3)

    dup = models.make_parcel("VPS1002", "Other", "Dindigul", 5.0, "standard")
    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1002"):
        hub.add(dup)

    assert hub.find("VPS1002") is p2
    assert hub.parcels_for("Madurai") == [p1, p3]


# AI-assisted tests: load_bookings
def test_load_bookings_official_csv():
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert len(rejected) == 7
    assert [r["line"] for r in rejected] == [5, 9, 10, 12, 13, 18, 20]
    for r in rejected:
        assert "line" in r and "reason" in r and r["reason"]

    assert hub.total_revenue() == 2085
    service_counts = {}
    for p in hub:
        service_counts[p.service] = service_counts.get(p.service, 0) + 1
    assert service_counts == {"standard": 4, "express": 4, "fragile": 3}

    assert hub.find("VPS1003").sender == "Arul Pharma"
    assert hub.find("VPS1011").weight_kg == 9.1


def test_load_bookings_header_only(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("parcel_id,sender,destination,weight_kg,service\n", encoding="utf-8")
    hub, rejected = vps.load_bookings(csv_file)
    assert len(hub) == 0
    assert rejected == []


def test_load_bookings_edge_cases(tmp_path):
    csv_file = tmp_path / "mixed.csv"
    csv_file.write_text(
        "parcel_id,sender,destination,weight_kg,service\n"
        "\n"
        "VPS1001,Sender A,Madurai,2.0\n"
        "VPS1002,Sender B,Karur,abc,standard\n"
        ",,,,\n"
        "VPS1003,Sender C,Madurai,2.0,standard\n"
        "VPS1003,Sender D,Karur,3.0,express\n"
        "VPS1004,Sender E,Thanjavur,1.0,standard\n",
        encoding="utf-8",
    )
    hub, rejected = vps.load_bookings(csv_file)
    assert len(hub) == 2
    assert hub.find("VPS1003") is not None
    assert hub.find("VPS1004") is not None
    assert [r["line"] for r in rejected] == [3, 4, 5, 7]


# AI-assisted tests: summary CLI command
def test_summary_cli_exact_output(capsys):
    exit_code = vps.main(["summary", "data/bookings.csv"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.splitlines() == [
        "Valid bookings: 11",
        "Rejected rows: 7",
        "Total charge: Rs 2085",
        "By service: express=4, fragile=3, standard=4",
    ]


def test_summary_cli_missing_file(capsys):
    exit_code = vps.main(["summary", "missing.csv"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert captured.out == ""
    assert captured.err.strip() == "Error: file not found: missing.csv"


def test_summary_cli_header_only(capsys, tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("parcel_id,sender,destination,weight_kg,service\n", encoding="utf-8")
    exit_code = vps.main(["summary", str(csv_file)])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.splitlines() == [
        "Valid bookings: 0",
        "Rejected rows: 0",
        "Total charge: Rs 0",
        "By service: express=0, fragile=0, standard=0",
    ]


# AI-assisted tests: export CLI command
def test_export_cli_official_csv_and_nested_dir(capsys, tmp_path):
    import json

    out_file = tmp_path / "nested" / "dir" / "report.json"
    exit_code = vps.main(["export", "data/bookings.csv", str(out_file)])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert captured.out.strip() == f"Wrote {out_file} (11 parcels)"
    assert out_file.exists()

    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert set(data.keys()) == {"valid_count", "rejected", "total_charge", "parcels"}
    assert data["valid_count"] == 11
    assert data["total_charge"] == 2085
    assert [r["line"] for r in data["rejected"]] == [5, 9, 10, 12, 13, 18, 20]
    assert len(data["parcels"]) == 11
    assert data["parcels"][0] == {
        "parcel_id": "VPS1001",
        "sender": "Sri Ganesh Stores",
        "destination": "Madurai",
        "weight_kg": 2.5,
        "service": "standard",
        "charge": 100,
    }
    assert data["parcels"][2]["parcel_id"] == "VPS1003"
    assert data["parcels"][2]["sender"] == "Arul Pharma"


def test_export_cli_missing_input(capsys, tmp_path):
    out_file = tmp_path / "report.json"
    exit_code = vps.main(["export", "missing.csv", str(out_file)])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error: file not found: missing.csv" in captured.err
    assert not out_file.exists()


def test_export_cli_header_only(capsys, tmp_path):
    import json

    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("parcel_id,sender,destination,weight_kg,service\n", encoding="utf-8")
    out_file = tmp_path / "report.json"
    exit_code = vps.main(["export", str(csv_file), str(out_file)])
    assert exit_code == 0
    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert data == {"valid_count": 0, "rejected": [], "total_charge": 0, "parcels": []}


# AI-assisted tests: route CLI command
def test_route_cli_valid_and_disconnected(capsys):
    code1 = vps.main(["route", "Tiruchirappalli", "Madurai"])
    out1 = capsys.readouterr().out.strip()
    assert code1 == 0
    assert out1 == "Tiruchirappalli -> Dindigul -> Madurai (165 km)"

    code2 = vps.main(["route", "Tiruchirappalli", "Rameswaram"])
    out2 = capsys.readouterr().out.strip()
    assert code2 == 0
    assert out2 == "No route from Tiruchirappalli to Rameswaram"

    code3 = vps.main(["route", "Madurai", "Madurai"])
    out3 = capsys.readouterr().out.strip()
    assert code3 == 0
    assert out3 == "Madurai (0 km)"


def test_route_cli_unknown_towns_and_missing_roads(capsys):
    code1 = vps.main(["route", "Trichy", "Madurai"])
    cap1 = capsys.readouterr()
    assert code1 == 1
    assert cap1.out == ""
    assert cap1.err.strip() == "Error: Unknown town: Trichy"

    code2 = vps.main(["route", "Madurai", "Atlantis"])
    cap2 = capsys.readouterr()
    assert code2 == 1
    assert cap2.err.strip() == "Error: Unknown town: Atlantis"

    code3 = vps.main(["route", "Madurai", "Karur", "--roads", "missing_roads.csv"])
    cap3 = capsys.readouterr()
    assert code3 == 1
    assert cap3.err.strip() == "Error: file not found: missing_roads.csv"


def test_route_cli_custom_roads(capsys, tmp_path):
    roads_file = tmp_path / "custom_roads.csv"
    roads_file.write_text("from,to,km\nA,B,10\nB,C,15\nA,C,40\n", encoding="utf-8")
    code = vps.main(["route", "A", "C", "--roads", str(roads_file)])
    out = capsys.readouterr().out.strip()
    assert code == 0
    assert out == "A -> B -> C (25 km)"


# AI-assisted tests: billing round_up_kg
def test_round_up_kg_regression():
    assert billing.round_up_kg(4.01) == 5
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4


# AI-assisted tests: billing chargeable_weight
def test_chargeable_weight_volumetric_higher():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5


def test_chargeable_weight_actual_higher():
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


# AI-assisted tests: billing parse_amount
def test_parse_amount_with_comma():
    assert billing.parse_amount("Rs 1,250") == 1250


def test_parse_amount_with_spaces():
    assert billing.parse_amount(" 980 ") == 980


def test_parse_amount_large_with_comma():
    assert billing.parse_amount("Rs 12,500") == 12500


# AI-assisted tests: billing discount_percent
@pytest.mark.parametrize(
    "amount,expected",
    [
        (4999, 0),
        (5000, 5),
        (5001, 5),
        (19999, 5),
        (20000, 10),
        (20001, 10),
    ],
)
def test_discount_percent_thresholds(amount, expected):
    assert billing.discount_percent(amount) == expected


# AI-assisted tests: billing add_line
def test_add_line_separate_default_calls_do_not_share_state():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]


def test_add_line_separate_default_calls_return_different_objects():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert first is not second


def test_add_line_explicit_list_accumulates():
    invoice = []
    res1 = billing.add_line("Parcel VPS1001", 100, invoice)
    res2 = billing.add_line("Parcel VPS1002", 90, invoice)
    assert res1 is invoice
    assert res2 is invoice
    assert invoice == [
        {"description": "Parcel VPS1001", "amount": 100},
        {"description": "Parcel VPS1002", "amount": 90},
    ]


# AI-assisted tests: billing invoice_total
def test_invoice_total_multiple_lines():
    assert billing.invoice_total([{"amount": 3000}, {"amount": 2500}]) == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165,
    }


def test_invoice_total_single_line():
    assert billing.invoice_total([{"amount": 4000}]) == {
        "subtotal": 4000,
        "discount": 0,
        "gst": 720,
        "total": 4720,
    }


def test_invoice_total_empty():
    assert billing.invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0,
    }

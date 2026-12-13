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

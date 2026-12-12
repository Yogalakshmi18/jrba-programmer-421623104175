
import pytest
from algorithms import (
    binary_search,
    merge_sort,
    find_duplicates,
    top_k_heaviest,
    build_graph,
    shortest_route
)


def test_binary_search_found():
    assert binary_search([10, 20, 30, 40], 30) == 2


def test_binary_search_not_found():
    assert binary_search([10, 20, 30], 50) == -1


def test_merge_sort_correct():
    assert merge_sort([5, 2, 8, 1]) == [1, 2, 5, 8]


def test_merge_sort_does_not_change_original():
    original = [5, 2, 8, 1]
    merge_sort(original)
    assert original == [5, 2, 8, 1]


def test_merge_sort_is_stable():
    items = [("A", 2), ("B", 1), ("C", 2)]
    result = merge_sort(items, key=lambda x: x[1])
    assert result == [("B", 1), ("A", 2), ("C", 2)]


def test_find_duplicates():
    assert find_duplicates(["A", "B", "A", "C", "B"]) == ["A", "B"]


def test_find_duplicates_empty():
    assert find_duplicates([]) == []


def test_top_k_heaviest():
    parcels = [("P1", 5), ("P2", 10), ("P3", 10)]
    assert top_k_heaviest(parcels, 2) == ["P2", "P3"]


def test_top_k_zero():
    assert top_k_heaviest([("P1", 5)], 0) == []


def test_top_k_greater_than_length():
    assert top_k_heaviest([("P1", 5)], 5) == ["P1"]


def test_build_graph_undirected():
    graph = build_graph([("A", "B", 5)])
    assert graph["A"]["B"] == 5
    assert graph["B"]["A"] == 5


def test_shortest_route():
    graph = build_graph([("A", "B", 5), ("B", "C", 3)])
    assert shortest_route(graph, "A", "C") == (8, ["A", "B", "C"])


def test_shortest_route_same_town():
    graph = build_graph([("A", "B", 5)])
    assert shortest_route(graph, "A", "A") == (0, ["A"])


def test_shortest_route_no_route():
    graph = build_graph([("A", "B", 5), ("C", "D", 7)])
    assert shortest_route(graph, "A", "D") == (None, [])


def test_shortest_route_unknown_town():
    graph = build_graph([("A", "B", 5)])
    with pytest.raises(ValueError, match="Unknown town"):
        shortest_route(graph, "A", "Z")

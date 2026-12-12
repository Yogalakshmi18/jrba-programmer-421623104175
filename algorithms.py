
"""Core algorithms for the JRBA Software Programmer assessment."""

import heapq


def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 if absent."""
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def merge_sort(items, key=None):
    """Return a new stable sorted list without changing the original."""
    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def find_duplicates(ids):
    """Return unique duplicate IDs in alphabetical order."""
    seen = set()
    duplicates = set()

    for item in ids:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return merge_sort(list(duplicates))


def top_k_heaviest(parcels, k):
    """Return parcel IDs ordered by weight descending, then ID ascending."""
    if k <= 0:
        return []

    ordered = merge_sort(
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel[0] for parcel in ordered[:k]]


def build_graph(rows):
    """Build an undirected weighted adjacency dictionary from road rows."""
    graph = {}

    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})
        graph.setdefault(town_b, {})

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph


def shortest_route(graph, start, end):
    """Find the shortest route using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        distance, town = heapq.heappop(queue)

        if distance > distances[town]:
            continue

        if town == end:
            break

        for neighbour, km in graph[town].items():
            new_distance = distance + km

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                previous[neighbour] = town
                heapq.heappush(queue, (new_distance, neighbour))

    if end not in distances:
        return (None, [])

    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return (distances[end], path)

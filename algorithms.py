def binary_search(sorted_items, target):
    """Return the index of target or -1 if absent."""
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


# AI-assisted (ChatGPT)
def merge_sort(items, key=None):
    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    return _merge(left, right, key)


def _merge(left, right, key):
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

    result.extend(left[i:])
    result.extend(right[j:])

    return result
    
# AI-assisted
def find_duplicates(ids):
    """Return repeated parcel IDs once in ascending order."""
    counts = {}
    has_nonstandard = False

    for parcel_id in ids:
        counts[parcel_id] = counts.get(parcel_id, 0) + 1
        if not (
            isinstance(parcel_id, str)
            and len(parcel_id) == 7
            and parcel_id.startswith("VPS")
            and parcel_id[3:].isdigit()
        ):
            has_nonstandard = True

    if has_nonstandard:
        duplicates = [parcel_id for parcel_id, count in counts.items() if count > 1]
        return merge_sort(duplicates)

    result = []
    for number in range(10000):
        parcel_id = f"VPS{number:04d}"

        if counts.get(parcel_id, 0) > 1:
            result.append(parcel_id)

    return result
# AI-assisted (ChatGPT)
def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""
    if k <= 0 or not parcels:
        return []

    ranked = merge_sort(parcels, key=lambda p: (-p[1], p[0]))

    return [p[0] for p in ranked[:k]]
# AI-assisted (ChatGPT)
def build_graph(rows):
    """Build a bidirectional weighted graph from road data."""
    graph = {}

    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})
        graph.setdefault(town_b, {})

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph
import heapq


# AI-assisted (ChatGPT)
def shortest_route(graph, start, end):
    """Find the shortest route using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    pq = [(0, start)]
    distances = {start: 0}
    predecessors = {}

    while pq:
        current_dist, town = heapq.heappop(pq)

        if current_dist > distances[town]:
            continue

        if town == end:
            break

        for neighbour, weight in graph[town].items():
            new_dist = current_dist + weight

            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                predecessors[neighbour] = town
                heapq.heappush(pq, (new_dist, neighbour))

    if end not in distances:
        return (None, [])

    path = []
    current = end

    while current != start:
        path.append(current)
        current = predecessors[current]

    path.append(start)
    path.reverse()

    return (distances[end], path)
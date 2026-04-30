"""Rescue the maximum number of bunnies within the time limit."""

from itertools import combinations, permutations


def _shortest_paths(times):
    distances = [row[:] for row in times]
    size = len(distances)

    for middle in range(size):
        for start in range(size):
            for end in range(size):
                candidate = distances[start][middle] + distances[middle][end]
                if candidate < distances[start][end]:
                    distances[start][end] = candidate

    return distances


def _route_time(distances, order):
    elapsed = 0
    current = 0

    for bunny in order:
        room = bunny + 1
        elapsed += distances[current][room]
        current = room

    return elapsed + distances[current][-1]


def solution(times, times_limit):
    """Return sorted bunny IDs for the best rescue plan."""
    distances = _shortest_paths(times)
    bunny_count = len(times) - 2

    if any(distances[index][index] < 0 for index in range(len(times))):
        return list(range(bunny_count))

    bunny_ids = range(bunny_count)
    for rescue_count in range(bunny_count, -1, -1):
        for rescued in combinations(bunny_ids, rescue_count):
            for order in permutations(rescued):
                if _route_time(distances, order) <= times_limit:
                    return list(rescued)

    return []

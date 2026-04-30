"""Minimize undistracted trainers with maximum matching."""

from collections import deque
from math import gcd


def _loops_forever(a, b):
    reduced_total = (a + b) // gcd(a, b)
    return reduced_total & (reduced_total - 1) != 0


def _build_graph(banana_list):
    graph = [[] for _ in banana_list]
    for left in range(len(banana_list)):
        for right in range(left + 1, len(banana_list)):
            if _loops_forever(banana_list[left], banana_list[right]):
                graph[left].append(right)
                graph[right].append(left)
    return graph


def _maximum_matching(graph):
    size = len(graph)
    match = [-1] * size
    parent = [-1] * size
    base = list(range(size))
    used = [False] * size
    blossom = [False] * size

    def lca(left, right):
        path = [False] * size
        while True:
            left = base[left]
            path[left] = True
            if match[left] == -1:
                break
            left = parent[match[left]]
        while True:
            right = base[right]
            if path[right]:
                return right
            right = parent[match[right]]

    def mark_path(vertex, common_base, child):
        while base[vertex] != common_base:
            blossom[base[vertex]] = True
            blossom[base[match[vertex]]] = True
            parent[vertex] = child
            child = match[vertex]
            vertex = parent[match[vertex]]

    def find_augmenting_path(root):
        for index in range(size):
            used[index] = False
            parent[index] = -1
            base[index] = index

        queue = deque([root])
        used[root] = True

        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex]:
                if base[vertex] == base[neighbor] or match[vertex] == neighbor:
                    continue

                neighbor_is_outer = (
                    neighbor == root
                    or (match[neighbor] != -1 and parent[match[neighbor]] != -1)
                )
                if neighbor_is_outer:
                    common_base = lca(vertex, neighbor)
                    for index in range(size):
                        blossom[index] = False
                    mark_path(vertex, common_base, neighbor)
                    mark_path(neighbor, common_base, vertex)

                    for index in range(size):
                        if blossom[base[index]]:
                            base[index] = common_base
                            if not used[index]:
                                used[index] = True
                                queue.append(index)
                elif parent[neighbor] == -1:
                    parent[neighbor] = vertex
                    if match[neighbor] == -1:
                        return neighbor
                    matched_neighbor = match[neighbor]
                    used[matched_neighbor] = True
                    queue.append(matched_neighbor)

        return -1

    for vertex in range(size):
        if match[vertex] != -1:
            continue

        endpoint = find_augmenting_path(vertex)
        while endpoint != -1:
            previous = parent[endpoint]
            next_endpoint = match[previous]
            match[endpoint] = previous
            match[previous] = endpoint
            endpoint = next_endpoint

    return sum(1 for partner in match if partner != -1) // 2


def solution(banana_list):
    """Return the smallest possible number of trainers left unpaired."""
    graph = _build_graph(banana_list)
    pairs = _maximum_matching(graph)
    return len(banana_list) - 2 * pairs

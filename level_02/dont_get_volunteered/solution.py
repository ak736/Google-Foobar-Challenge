"""Find the shortest path for a knight on an 8x8 chessboard."""

from collections import deque


BOARD_SIZE = 8
MOVES = (
    (1, 2),
    (2, 1),
    (2, -1),
    (1, -2),
    (-1, -2),
    (-2, -1),
    (-2, 1),
    (-1, 2),
)


def _to_xy(square):
    return square % BOARD_SIZE, square // BOARD_SIZE


def _to_square(x, y):
    return y * BOARD_SIZE + x


def solution(src, dest):
    """Return the minimum number of knight moves from src to dest."""
    if src == dest:
        return 0

    queue = deque([(src, 0)])
    visited = {src}

    while queue:
        square, distance = queue.popleft()
        x, y = _to_xy(square)

        for dx, dy in MOVES:
            nx, ny = x + dx, y + dy
            if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE:
                next_square = _to_square(nx, ny)
                if next_square == dest:
                    return distance + 1
                if next_square not in visited:
                    visited.add(next_square)
                    queue.append((next_square, distance + 1))

    return -1

"""Count staircases made from strictly increasing step heights."""


def solution(n):
    """Return the number of valid staircases that can be built from n bricks."""
    partitions = [0] * (n + 1)
    partitions[0] = 1

    for step_height in range(1, n + 1):
        for total in range(n, step_height - 1, -1):
            partitions[total] += partitions[total - step_height]

    return partitions[n] - 1

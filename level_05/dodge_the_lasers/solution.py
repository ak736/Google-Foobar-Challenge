"""Sum the first n terms of floor(k * sqrt(2)) exactly."""

from math import isqrt


def _floor_n_sqrt2(n):
    return isqrt(2 * n * n)


def _beatty_sum(n):
    if n == 0:
        return 0

    smaller_n = _floor_n_sqrt2(n) - n
    return (
        n * smaller_n
        + n * (n + 1) // 2
        - smaller_n * (smaller_n + 1) // 2
        - _beatty_sum(smaller_n)
    )


def solution(s):
    """Return the Beatty sequence prefix sum as a decimal string."""
    return str(_beatty_sum(int(s)))

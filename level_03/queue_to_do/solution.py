"""Compute the security checksum for staggered worker ID ranges."""


def _xor_to(n):
    if n < 0:
        return 0
    pattern = (n, 1, n + 1, 0)
    return pattern[n % 4]


def _xor_range(start, end):
    return _xor_to(end) ^ _xor_to(start - 1)


def solution(start, length):
    """Return the XOR checksum over the triangular queue slice."""
    checksum = 0
    for row in range(length):
        row_start = start + row * length
        row_end = row_start + length - row - 1
        checksum ^= _xor_range(row_start, row_end)
    return checksum

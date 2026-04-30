import unittest

from .solution import solution


def brute_force(start, length):
    checksum = 0
    for row in range(length):
        row_start = start + row * length
        for worker_id in range(row_start, row_start + length - row):
            checksum ^= worker_id
    return checksum


class QueueToDoTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution(0, 3), 2)
        self.assertEqual(solution(17, 4), 14)

    def test_single_worker(self):
        self.assertEqual(solution(10, 1), 10)

    def test_matches_brute_force_for_small_ranges(self):
        for start in range(0, 12):
            for length in range(1, 8):
                self.assertEqual(solution(start, length), brute_force(start, length))


if __name__ == "__main__":
    unittest.main()

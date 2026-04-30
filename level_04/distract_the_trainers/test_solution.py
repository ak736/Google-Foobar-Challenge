import unittest

from .solution import _maximum_matching, solution


class DistractTheTrainersTests(unittest.TestCase):
    def test_public_example(self):
        self.assertEqual(solution([1, 7, 3, 21, 13, 19]), 0)

    def test_no_distracting_pair(self):
        self.assertEqual(solution([1, 1]), 2)
        self.assertEqual(solution([1, 1, 1, 1]), 4)

    def test_one_trainer_left(self):
        self.assertEqual(solution([1, 1, 2]), 1)

    def test_blossom_matching_on_odd_cycle_with_tail(self):
        graph = [
            [1, 2],
            [0, 2],
            [0, 1, 3],
            [2],
        ]
        self.assertEqual(_maximum_matching(graph), 2)


if __name__ == "__main__":
    unittest.main()

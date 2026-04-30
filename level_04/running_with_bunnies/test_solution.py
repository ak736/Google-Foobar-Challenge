import unittest

from .solution import solution


class RunningWithBunniesTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(
            solution(
                [
                    [0, 2, 2, 2, -1],
                    [9, 0, 2, 2, -1],
                    [9, 3, 0, 2, -1],
                    [9, 3, 2, 0, -1],
                    [9, 3, 2, 2, 0],
                ],
                1,
            ),
            [1, 2],
        )
        self.assertEqual(
            solution(
                [
                    [0, 1, 1, 1, 1],
                    [1, 0, 1, 1, 1],
                    [1, 1, 0, 1, 1],
                    [1, 1, 1, 0, 1],
                    [1, 1, 1, 1, 0],
                ],
                3,
            ),
            [0, 1],
        )

    def test_negative_cycle_rescues_every_bunny(self):
        self.assertEqual(
            solution(
                [
                    [0, 1, 5, 5],
                    [1, 0, -3, 1],
                    [1, 1, 0, 1],
                    [1, 1, 1, 0],
                ],
                1,
            ),
            [0, 1],
        )

    def test_lexicographically_smallest_maximum_rescue(self):
        self.assertEqual(
            solution(
                [
                    [0, 1, 1, 9],
                    [1, 0, 9, 1],
                    [1, 9, 0, 1],
                    [9, 1, 1, 0],
                ],
                2,
            ),
            [0],
        )


if __name__ == "__main__":
    unittest.main()

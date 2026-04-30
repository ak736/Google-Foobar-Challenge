import unittest

from .solution import solution


class DontGetVolunteeredTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution(0, 1), 3)
        self.assertEqual(solution(19, 36), 1)

    def test_same_square(self):
        self.assertEqual(solution(42, 42), 0)

    def test_opposite_corners(self):
        self.assertEqual(solution(0, 63), 6)


if __name__ == "__main__":
    unittest.main()

import unittest

from .solution import solution


class GrandestStaircaseTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution(3), 1)
        self.assertEqual(solution(200), 487067745)

    def test_small_counts(self):
        self.assertEqual(solution(4), 1)
        self.assertEqual(solution(5), 2)
        self.assertEqual(solution(10), 9)


if __name__ == "__main__":
    unittest.main()

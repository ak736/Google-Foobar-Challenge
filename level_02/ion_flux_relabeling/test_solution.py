import unittest

from .solution import solution


class IonFluxRelabelingTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution(3, [7, 3, 5, 1]), [-1, 7, 6, 3])
        self.assertEqual(solution(5, [19, 14, 28]), [21, 15, 29])

    def test_single_node_tree(self):
        self.assertEqual(solution(1, [1]), [-1])

    def test_leaf_parents(self):
        self.assertEqual(solution(4, [1, 4, 8, 11]), [3, 6, 10, 13])


if __name__ == "__main__":
    unittest.main()

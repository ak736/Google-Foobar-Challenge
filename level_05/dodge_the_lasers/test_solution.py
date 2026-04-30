import unittest

from .solution import solution


class DodgeTheLasersTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution("5"), "19")
        self.assertEqual(solution("77"), "4208")

    def test_small_values(self):
        self.assertEqual(solution("1"), "1")
        self.assertEqual(solution("2"), "3")
        self.assertEqual(solution("10"), "73")

    def test_large_value_does_not_use_floats(self):
        self.assertEqual(
            solution("100000000000000000000"),
            "7071067811865475244029154299167145145289",
        )


if __name__ == "__main__":
    unittest.main()

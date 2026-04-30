import unittest

from .solution import solution


class FuelInjectionPerfectionTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(solution("4"), 2)
        self.assertEqual(solution("15"), 5)

    def test_special_case_three(self):
        self.assertEqual(solution("3"), 2)

    def test_power_of_two(self):
        self.assertEqual(solution("1024"), 10)

    def test_already_one(self):
        self.assertEqual(solution("1"), 0)


if __name__ == "__main__":
    unittest.main()

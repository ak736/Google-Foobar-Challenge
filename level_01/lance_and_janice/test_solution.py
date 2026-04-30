import unittest

from .solution import solution


class LanceAndJaniceTests(unittest.TestCase):
    def test_public_examples(self):
        self.assertEqual(
            solution("wrw blf hvv ozhg mrtsg'h vkrhlwv?"),
            "did you see last night's episode?",
        )
        self.assertEqual(
            solution("Yvzs! I xzm'g yvorvev Lzmxv olhg srh qly zg gsv xlolmb!!"),
            "Yeah! I can't believe Lance lost his job at the colony!!",
        )

    def test_non_lowercase_characters_are_preserved(self):
        self.assertEqual(solution("abc XYZ 123!?"), "zyx XYZ 123!?")


if __name__ == "__main__":
    unittest.main()

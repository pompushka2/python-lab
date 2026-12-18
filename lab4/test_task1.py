
import unittest
from task1 import count_vowels


class TestCountVowels(unittest.TestCase):

    def test_normal_string(self):
        self.assertEqual(count_vowels("hello"), 2)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg"), 0)

    def test_uppercase_letters(self):
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("HeLLo WoRLd"), 3)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("123!@#"), 0)

    def test_only_vowels(self):
        self.assertEqual(count_vowels("aeiou"), 5)


if __name__ == "__main__":
    unittest.main()

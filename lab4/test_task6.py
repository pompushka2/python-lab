import unittest
from task6 import compress_string


class TestCompress(unittest.TestCase):
    def test_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")

    def test_no_repeats(self):
        self.assertEqual(compress_string("abcdef"), "abcdef")

    def test_one_char(self):
        self.assertEqual(compress_string("x"), "x")

    def test_empty(self):
        self.assertEqual(compress_string(""), "")
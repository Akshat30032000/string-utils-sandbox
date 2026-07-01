import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from string_utils import slugify, is_palindrome


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_special_characters(self):
        self.assertEqual(slugify("Café & Bar!"), "caf-bar")


class TestIsPalindrome(unittest.TestCase):
    def test_true_case(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))

    def test_false_case(self):
        self.assertFalse(is_palindrome("Not a palindrome"))


if __name__ == "__main__":
    unittest.main()

import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from string_utils import slugify, truncate, is_palindrome


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_special_characters(self):
        self.assertEqual(slugify("Café & Bar!"), "caf-bar")


class TestTruncate(unittest.TestCase):
    def test_shorter_than_limit_is_unchanged(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_longer_than_limit_gets_ellipsis(self):
        self.assertEqual(truncate("hello world", 5), "hello...")


class TestIsPalindrome(unittest.TestCase):
    def test_true_case(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))

    def test_false_case(self):
        self.assertFalse(is_palindrome("Not a palindrome"))


if __name__ == "__main__":
    unittest.main()

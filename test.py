import unittest
from main import capitalize_words


class TestCapitalizeWords(unittest.TestCase):

    def test_one_word(self):
        self.assertEqual(capitalize_words("hello"), "Hello")

    def test_multiple_words(self):
        self.assertEqual(capitalize_words("hello world"), "Hello World")

    def test_empty_sentence(self):
        self.assertEqual(capitalize_words(""), "")


if __name__ == "__main__":
    unittest.main()

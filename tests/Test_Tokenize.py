
import unittest

from pytextprep.steps.tokenize import (
    word_tokenize,
    sent_tokenize
)


class TestWordTokenize(unittest.TestCase):

    def test_basic_words(self):
        self.assertEqual(
            word_tokenize("Hello world"),
            ["Hello", "world"]
        )

    def test_internal_apostrophe(self):
        self.assertEqual(
            word_tokenize("I don't know"),
            ["I", "don't", "know"]
        )

    def test_curly_apostrophe(self):
        self.assertEqual(
            word_tokenize("It’s a beautiful day"),
            ["It’s", "a", "beautiful", "day"]
        )

    def test_hyphenated_words(self):
        self.assertEqual(
            word_tokenize("I love ice-cream"),
            ["I", "love", "ice-cream"]
        )

    def test_punctuation(self):
        self.assertEqual(
            word_tokenize("Hello, world! How are you?"),
            ["Hello", "world", "How", "are", "you"]
        )

    def test_numbers(self):
        self.assertEqual(
            word_tokenize("Python 3 is great"),
            ["Python", "3", "is", "great"]
        )

    def test_empty_string(self):
        self.assertEqual(word_tokenize(""), [])

    def test_whitespace_only(self):
        self.assertEqual(word_tokenize("   \n\t "), [])

    def test_not_string(self):
        with self.assertRaisesRegex(TypeError, "expected str, got int"):
            word_tokenize(123)


class TestSentTokenize(unittest.TestCase):

    def test_basic_sentences(self):
        self.assertEqual(
            sent_tokenize("Hello world. How are you? I am fine!"),
            ["Hello world.", "How are you?", "I am fine!"]
        )

    def test_exclamation_mark(self):
        self.assertEqual(
            sent_tokenize("Hello! How are you?"),
            ["Hello!", "How are you?"]
        )

    def test_abbreviation_dr(self):
        self.assertEqual(
            sent_tokenize("Dr. Smith is here. Welcome!"),
            ["Dr. Smith is here.", "Welcome!"]
        )

    def test_abbreviation_mr(self):
        self.assertEqual(
            sent_tokenize("Mr. John arrived. He is here."),
            ["Mr. John arrived.", "He is here."]
        )

    def test_abbreviation_eg(self):
        self.assertEqual(
            sent_tokenize("Use e.g. Python and Java. They are popular."),
            ["Use e.g. Python and Java.", "They are popular."]
        )

    def test_decimal_numbers(self):
        self.assertEqual(
            sent_tokenize("Pi is 3.14. This is a number."),
            ["Pi is 3.14.", "This is a number."]
        )

    def test_empty_string(self):
        self.assertEqual(sent_tokenize(""), [])

    def test_whitespace_only(self):
        self.assertEqual(sent_tokenize("   \n\t "), [])

    def test_not_string(self):
        with self.assertRaisesRegex(TypeError, "expected str, got int"):
            sent_tokenize(123)


if __name__ == "__main__":
    unittest.main()

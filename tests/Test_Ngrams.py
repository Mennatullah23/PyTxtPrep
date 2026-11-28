
import unittest

from pytextprep.steps.ngrams import ngrams, char_ngrams


class TestNgrams(unittest.TestCase):

    def test_unigrams(self):
        self.assertEqual(
            ngrams(["I", "love", "Python"], 1),
            [("I",), ("love",), ("Python",)]
        )

    def test_bigrams(self):
        self.assertEqual(
            ngrams(["I", "love", "Python"], 2),
            [("I", "love"), ("love", "Python")]
        )

    def test_trigrams(self):
        self.assertEqual(
            ngrams(["I", "love", "Python"], 3),
            [("I", "love", "Python")]
        )

    def test_n_larger_than_tokens(self):
        self.assertEqual(
            ngrams(["Hello"], 2),
            []
        )

    def test_empty_tokens(self):
        self.assertEqual(
            ngrams([], 2),
            []
        )

    def test_invalid_tokens_type(self):
        with self.assertRaises(TypeError):
            ngrams("hello", 2)

    def test_invalid_token_element(self):
        with self.assertRaises(TypeError):
            ngrams(["hello", 123], 2)

    def test_invalid_n_type(self):
        with self.assertRaises(TypeError):
            ngrams(["hello"], "2")

    def test_boolean_n(self):
        with self.assertRaises(TypeError):
            ngrams(["hello"], True)

    def test_zero_n(self):
        with self.assertRaises(ValueError):
            ngrams(["hello"], 0)


class TestCharNgrams(unittest.TestCase):

    def test_character_unigrams(self):
        self.assertEqual(
            char_ngrams("hello", 1),
            ["h", "e", "l", "l", "o"]
        )

    def test_character_bigrams(self):
        self.assertEqual(
            char_ngrams("hello", 2),
            ["he", "el", "ll", "lo"]
        )

    def test_character_trigrams(self):
        self.assertEqual(
            char_ngrams("hello", 3),
            ["hel", "ell", "llo"]
        )

    def test_n_larger_than_word(self):
        self.assertEqual(
            char_ngrams("hi", 3),
            []
        )

    def test_empty_word(self):
        self.assertEqual(
            char_ngrams("", 2),
            []
        )

    def test_invalid_word_type(self):
        with self.assertRaises(TypeError):
            char_ngrams(123, 2)

    def test_invalid_n_type(self):
        with self.assertRaises(TypeError):
            char_ngrams("hello", "2")

    def test_boolean_n(self):
        with self.assertRaises(TypeError):
            char_ngrams("hello", True)

    def test_zero_n(self):
        with self.assertRaises(ValueError):
            char_ngrams("hello", 0)


if __name__ == "__main__":
    unittest.main()


import unittest

from pytextprep.steps.morphology import lemmatize


class TestLemmatize(unittest.TestCase):

    def test_irregular_nouns(self):
        self.assertEqual(
            lemmatize("children men women mice"),
            "child man woman mouse"
        )

    def test_irregular_verbs(self):
        self.assertEqual(
            lemmatize("went gone was were is are am"),
            "go go be be be be be"
        )

    def test_irregular_adjectives(self):
        self.assertEqual(
            lemmatize("better best"),
            "good good"
        )

    def test_ies_to_y(self):
        self.assertEqual(
            lemmatize("studies"),
            "study"
        )

    def test_es_after_s_x_z_ch_sh(self):
        self.assertEqual(
            lemmatize("boxes watches dishes quizzes"),
            "box watch dish quizz"
        )

    def test_remove_final_s(self):
        self.assertEqual(
            lemmatize("cats dogs books"),
            "cat dog book"
        )

    def test_preserve_ss_us_is_endings(self):
        self.assertEqual(
            lemmatize("class bus analysis"),
            "class bus analysis"
        )

    def test_unchanged_words(self):
        self.assertEqual(
            lemmatize("this his its news series species"),
            "this his its news series species"
        )

    def test_capitalization(self):
        self.assertEqual(
            lemmatize("Children STUDIES Dogs"),
            "Child STUDY Dog"
        )

    def test_sentence(self):
        self.assertEqual(
            lemmatize("Children are playing with boxes."),
            "Child be playing with box."
        )

    def test_empty_string(self):
        self.assertEqual(lemmatize(""), "")

    def test_whitespace(self):
        self.assertEqual(lemmatize("   "), "   ")

    def test_not_string(self):
        with self.assertRaises(TypeError):
            lemmatize(123)


if __name__ == "__main__":
    unittest.main()

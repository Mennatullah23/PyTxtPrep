
import unittest

from pytextprep.pipeline import Pipeline
from pytextprep.exceptions import (
    UnknownStepError,
    InvalidStepParamsError,
)


class TestPipeline(unittest.TestCase):

    def test_single_step(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        self.assertEqual(
            pipeline.transform("HELLO"),
            "hello"
        )

    def test_multiple_steps(self):
        pipeline = Pipeline([
            ("lowercase", {}),
            ("remove_punctuation", {})
        ])

        self.assertEqual(
            pipeline.transform("HELLO!!!"),
            "hello"
        )

    def test_empty_pipeline(self):
        pipeline = Pipeline([])

        self.assertEqual(
            pipeline.transform("  Hi  "),
            "  Hi  "
        )

    def test_transform_return_tokens(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        self.assertEqual(
            pipeline.transform("HELLO WORLD", return_tokens=True),
            ["hello", "world"]
        )

    def test_transform_batch(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        self.assertEqual(
            pipeline.transform_batch(["HELLO", "WORLD"]),
            ["hello", "world"]
        )

    def test_transform_batch_with_tokens(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        self.assertEqual(
            pipeline.transform_batch(
                ["HELLO WORLD", "PYTHON"],
                return_tokens=True
            ),
            [["hello", "world"], ["python"]]
        )

    def test_unknown_step(self):
        with self.assertRaises(UnknownStepError):
            Pipeline([
                ("unknown_step", {})
            ])

    def test_similar_step_suggestion(self):
        with self.assertRaisesRegex(
            UnknownStepError,
            "Did you mean"
        ):
            Pipeline([
                ("lowercas", {})
            ])

    def test_unknown_parameter(self):
        with self.assertRaises(InvalidStepParamsError):
            Pipeline([
                ("remove_urls", {"replace_wit": ""})
            ])

    def test_steps_property(self):
        pipeline = Pipeline([
            ("lowercase", {}),
            ("remove_urls", {"replace_with": ""})
        ])

        self.assertEqual(
            pipeline.steps,
            [
                ("lowercase", {}),
                ("remove_urls", {"replace_with": ""})
            ]
        )

    def test_steps_must_be_list(self):
        with self.assertRaises(TypeError):
            Pipeline(("lowercase", {}))

    def test_invalid_step_format(self):
        with self.assertRaises(InvalidStepParamsError):
            Pipeline([
                ("lowercase", {}, "extra")
            ])

    def test_invalid_parameters_type(self):
        with self.assertRaises(TypeError):
            Pipeline([
                ("lowercase", [])
            ])

    def test_invalid_text_type(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        with self.assertRaises(TypeError):
            pipeline.transform(123)

    def test_invalid_return_tokens_type(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        with self.assertRaises(TypeError):
            pipeline.transform("HELLO", return_tokens=1)

    def test_invalid_batch_input(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        with self.assertRaises(TypeError):
            pipeline.transform_batch("HELLO")

    def test_invalid_batch_element(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        with self.assertRaises(TypeError):
            pipeline.transform_batch(["HELLO", 123])

    def test_repr(self):
        pipeline = Pipeline([
            ("lowercase", {})
        ])

        self.assertIn("lowercase", repr(pipeline))


if __name__ == "__main__":
    unittest.main()


import difflib
import inspect

from collections.abc import Iterable
from typing import Any

# Import step modules to register their functions.
from pytextprep.steps import (
    cleaning,
    filtering,
    morphology,
)

from pytextprep.steps.tokenize import word_tokenize
from pytextprep.registry import get_step, available_steps

from pytextprep.exceptions import (
    UnknownStepError,
    InvalidStepParamsError,
    PipelineError,
)


def validate(name: str, kwargs: dict[str, Any]) -> None:
    """
    Validate a step name and its parameters.

    Example:
        >>> validate("lowercase", {})
    """
    if not isinstance(name, str):
        raise TypeError(
            f"expected str, got {type(name).__name__}"
        )

    if not isinstance(kwargs, dict):
        raise TypeError(
            f"expected dict, got {type(kwargs).__name__}"
        )

    if not all(isinstance(key, str) for key in kwargs):
        raise TypeError("All parameter names must be strings.")

    registered_steps = available_steps()

    if name not in registered_steps:
        hint = difflib.get_close_matches(
            name, registered_steps, n=1
        )

        message = f"'{name}' is not a registered step."

        if hint:
            message += f" Did you mean '{hint[0]}'?"

        raise UnknownStepError(message)

    func = get_step(name)
    signature = inspect.signature(func)

    parameters = list(signature.parameters.values())

    if not parameters:
        raise InvalidStepParamsError(
            f"Step '{name}' must accept a text argument."
        )

    try:
        signature.bind("sample text", **kwargs)
    except TypeError as error:
        raise InvalidStepParamsError(
            f"Invalid parameters for step '{name}': {error}"
        ) from error


class Pipeline:
    """
    Apply registered preprocessing steps sequentially.

    Example:
        >>> pipeline = Pipeline([
        ...     ("lowercase", {}),
        ...     ("remove_punctuation", {})
        ... ])
        >>> pipeline.transform("HELLO!")
        'hello'
    """

    def __init__(
        self,
        steps: list[tuple[str, dict[str, Any]]]
    ) -> None:

        if not isinstance(steps, list):
            raise TypeError(
                f"expected list, got {type(steps).__name__}"
            )

        self._steps = []

        for item in steps:

            if not isinstance(item, tuple) or len(item) != 2:
                raise InvalidStepParamsError(
                    "Each step must be a tuple: (name, parameters)."
                )

            name, params = item

            validate(name, params)

            func = get_step(name)

            self._steps.append(
                (name, dict(params), func)
            )

    @property
    def steps(self) -> list[tuple[str, dict[str, Any]]]:
        """Return configured step names and their parameters."""
        return [
            (name, params.copy())
            for name, params, func in self._steps
        ]

    def transform(
        self,
        text: str,
        return_tokens: bool = False
    ) -> str | list[str]:
        """
        Apply all pipeline steps to one text.

        Example:
            >>> Pipeline([("lowercase", {})]).transform("HELLO")
            'hello'
        """
        if not isinstance(text, str):
            raise TypeError(
                f"expected str, got {type(text).__name__}"
            )

        if not isinstance(return_tokens, bool):
            raise TypeError(
                "return_tokens must be a bool."
            )

        for name, params, func in self._steps:

            result = func(text, **params)

            if not isinstance(result, str):
                raise PipelineError(
                    f"Step '{name}' must return str, "
                    f"got {type(result).__name__}."
                )

            text = result

        if return_tokens:
            return word_tokenize(text)

        return text

    def transform_batch(
        self,
        texts: Iterable[str],
        return_tokens: bool = False
    ) -> list[str] | list[list[str]]:
        """
        Apply the pipeline to multiple texts.

        Example:
            >>> pipeline = Pipeline([("lowercase", {})])
            >>> pipeline.transform_batch(["HELLO", "WORLD"])
            ['hello', 'world']
        """
        if isinstance(texts, (str, bytes)):
            raise TypeError(
                "texts must be an iterable of strings, not a string."
            )

        if not isinstance(return_tokens, bool):
            raise TypeError(
                "return_tokens must be a bool."
            )

        try:
            iterator = iter(texts)
        except TypeError as error:
            raise TypeError(
                f"expected an iterable, got {type(texts).__name__}"
            ) from error

        return [
            self.transform(text, return_tokens=return_tokens)
            for text in iterator
        ]

    def __repr__(self) -> str:
        lines = [
            f"    {name}({params})"
            for name, params, func in self._steps
        ]

        return (
            "Pipeline(\n"
            + "\n".join(lines)
            + "\n)"
        )

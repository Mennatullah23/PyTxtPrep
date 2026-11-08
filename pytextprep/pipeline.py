import difflib
import inspect

from pytextprep.steps import filtering, tokenize, morphology
from pytextprep.steps.tokenize import word_tokenize

from pytextprep.registry import get_step, available_steps
from pytextprep.exceptions import (
    UnknownStepError,
    InvalidStepParamsError,
)


def validate(name, kwargs):
    # Validate a step name and its parameters.

    if not isinstance(name, str):
        raise TypeError("Step name must be a string.")

    if not isinstance(kwargs, dict):
        raise TypeError("Step parameters must be a dictionary.")

    registered_steps = available_steps()

    if name not in registered_steps:
        hint = difflib.get_close_matches(
            name, registered_steps, n=1
        )

        msg = f"'{name}' is not a registered step."

        if hint:
            msg += f" Did you mean '{hint[0]}'?"

        raise UnknownStepError(msg)

    func = get_step(name)
    signature = inspect.signature(func)

    # Ignore the first parameter (text).
    parameters = list(signature.parameters.values())[1:]

    allowed_params = {
        param.name
        for param in parameters
        if param.kind not in (
            inspect.Parameter.VAR_POSITIONAL,
            inspect.Parameter.VAR_KEYWORD,
        )
    }

    unknown = set(kwargs) - allowed_params

    if unknown:
        bad = sorted(unknown)[0]

        hint = difflib.get_close_matches(
            bad, sorted(allowed_params), n=1
        )

        msg = (
            f"Step '{name}' got unknown parameter '{bad}'."
        )

        if hint:
            msg += f" Did you mean '{hint[0]}'?"

        raise InvalidStepParamsError(
            msg + f" Allowed: {sorted(allowed_params)}"
        )

    missing = {
        param.name
        for param in parameters
        if param.default is inspect.Parameter.empty
        and param.kind not in (
            inspect.Parameter.VAR_POSITIONAL,
            inspect.Parameter.VAR_KEYWORD,
        )
    } - set(kwargs)

    if missing:
        raise InvalidStepParamsError(
            f"Step '{name}' is missing required parameter(s): "
            f"{sorted(missing)}"
        )


class Pipeline:
    # Apply preprocessing steps sequentially.

    def __init__(self, steps):

        if not isinstance(steps, list):
            raise TypeError("steps must be a list.")

        self.steps = []

        for item in steps:

            if not isinstance(item, tuple) or len(item) != 2:
                raise InvalidStepParamsError(
                    "Each step must be a tuple: (name, parameters)."
                )

            name, params = item

            validate(name, params)

            func = get_step(name)

            self.steps.append(
                (name, dict(params), func)
            )

    def transform(self, text, return_tokens=False):
        # Apply all steps to one text.

        if not isinstance(text, str):
            raise TypeError("Input text must be a string.")

        for name, params, func in self.steps:
            text = func(text, **params)

            if not isinstance(text, str):
                raise TypeError(
                    f"Step '{name}' must return a string "
                    "to continue the pipeline."
                )

        if return_tokens:
            return word_tokenize(text)

        return text

    def transform_batch(self, texts, return_tokens=False):
        """Apply the pipeline to multiple texts."""

        return [
            self.transform(text, return_tokens=return_tokens)
            for text in texts
        ]

    def __repr__(self):
        lines = []

        for name, params, func in self.steps:
            lines.append(f"    {name}({params})")

        return "Pipeline(\n" + "\n".join(lines) + "\n)"


"""Custom exceptions used by the PyTextPrep library."""


class PyTextPrepError(Exception):
    """Base exception for all PyTextPrep errors."""


class UnknownStepError(PyTextPrepError, KeyError):
    """Raised when a requested preprocessing step is not registered."""


class InvalidStepError(PyTextPrepError, TypeError):
    """Raised when a preprocessing step has an invalid configuration."""


class InvalidStepParamsError(PyTextPrepError, ValueError):
    """Raised when step parameters are invalid."""


class PipelineError(PyTextPrepError):
    """Raised when an error occurs while executing the pipeline."""

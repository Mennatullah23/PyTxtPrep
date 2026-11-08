class PyTextPrepError(Exception):
    """Base exception for all PyTextPrep errors."""
    pass

class UnknownStepError(PyTextPrepError, KeyError):
    """Raised when a requested preprocessing step is not registered."""
    pass

class InvalidStepError(PyTextPrepError, TypeError):
    """Raised when a preprocessing step has an invalid configuration."""
    pass

class PipelineError(PyTextPrepError):
    """Raised when an error occurs while executing the pipeline."""
    pass
class InvalidStepParamsError(PyTextPrepError, ValueError):
    """Raised when step parameters are invalid."""
    pass

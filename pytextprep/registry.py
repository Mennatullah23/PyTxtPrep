
from collections.abc import Callable
from typing import Any


REGISTRY: dict[str, Callable[..., Any]] = {}


def register_step(name: str):
    """
    Register a preprocessing function under a unique name.

    Example:
        >>> @register_step("clean_text")
        ... def clean_text(text):
        ...     return text.strip()
    """
    if not isinstance(name, str):
        raise TypeError(
            f"expected str for step name, got {type(name).__name__}"
        )

    if not name.strip():
        raise ValueError("Step name cannot be empty.")

    if name != name.strip():
        raise ValueError("Step name cannot contain surrounding whitespace.")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        if not callable(func):
            raise TypeError("Registered step must be callable.")

        if name in REGISTRY:
            raise ValueError(
                f"Step '{name}' is already registered."
            )

        REGISTRY[name] = func
        return func

    return decorator


def get_step(name: str) -> Callable[..., Any]:
    """
    Return a registered step by name.

    Raises:
        KeyError: If the step is not registered.
    """
    if not isinstance(name, str):
        raise TypeError(
            f"expected str for step name, got {type(name).__name__}"
        )

    if name not in REGISTRY:
        raise KeyError(f"Step '{name}' is not registered.")

    return REGISTRY[name]


def available_steps() -> list[str]:
    """
    Return the names of all registered steps.

    Example:
        >>> available_steps()
        ['clean_text']
    """
    return sorted(REGISTRY)

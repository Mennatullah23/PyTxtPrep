
import re
import unicodedata
from functools import wraps
from typing import Callable, TypeVar
from pytextprep.registry import register_step
F = TypeVar("F", bound=Callable)


def requires_str(func: F) -> F:
    """Validate that the first argument is a string."""
    @wraps(func)
    def wrapper(text: str, *args, **kwargs):
        if not isinstance(text, str):
            raise TypeError(
                f"expected str, got {type(text).__name__}"
            )
        return func(text, *args, **kwargs)

    return wrapper  # type: ignore[return-value]


def is_emoji(char: str) -> bool:
    """
    Check whether a single character belongs to common emoji ranges.

    Example:
        >>> is_emoji("😀")
        True
        >>> is_emoji("A")
        False
    """
    if not isinstance(char, str):
        raise TypeError(
            f"expected str, got {type(char).__name__}"
        )

    if len(char) != 1:
        return False

    code_point = ord(char)

    return (
        0x1F300 <= code_point <= 0x1FAFF
        or 0x1F1E6 <= code_point <= 0x1F1FF
        or 0x2600 <= code_point <= 0x27BF
    )


URL_PATTERN = re.compile(
    r"\b(?:https?://|www\.)[^\s<>()]*[^\s<>().,!?;:)]",
    re.IGNORECASE,
)

EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

REPEATED_LETTERS_PATTERN = re.compile(
    r"([^\W\d_])\1{2,}",
    re.UNICODE,
)

@register_step("lowercase")
@requires_str
def lowercase(text: str) -> str:
    """
    Convert text to lowercase using Unicode case folding.

    Example:
        >>> lowercase("HELLO World")
        'hello world'
    """
    return text.casefold()

@register_step("normalize_whitespace")
@requires_str
def normalize_whitespace(text: str) -> str:
    """
    Replace consecutive whitespace with one space and strip the text.

    Example:
        >>> normalize_whitespace("  Hello   World  ")
        'Hello World'
    """
    return re.sub(r"\s+", " ", text).strip()

@register_step("remove_urls")
@requires_str
def remove_urls(text: str, replace_with: str = "") -> str:
    """
    Remove URLs or replace them with a custom string.

    Example:
        >>> remove_urls("Visit https://example.com!")
        'Visit !'
        >>> remove_urls("Visit www.example.com", replace_with="[URL]")
        'Visit [URL]'
    """
    if not isinstance(replace_with, str):
        raise TypeError(
            f"expected str for replace_with, got {type(replace_with).__name__}"
        )

    cleaned_text = URL_PATTERN.sub(
        lambda match: f" {replace_with} ",
        text,
    )

    return normalize_whitespace(cleaned_text)

@register_step("remove_emails")
@requires_str
def remove_emails(text: str, replace_with: str = "") -> str:
    """
    Remove email addresses or replace them with a custom string.

    Example:
        >>> remove_emails("Contact me at user@example.com")
        'Contact me at'
        >>> remove_emails("user@example.com", replace_with="[EMAIL]")
        '[EMAIL]'
    """
    if not isinstance(replace_with, str):
        raise TypeError(
            f"expected str for replace_with, got {type(replace_with).__name__}"
        )

    cleaned_text = EMAIL_PATTERN.sub(
        lambda match: f" {replace_with} ",
        text,
    )

    return normalize_whitespace(cleaned_text)

@register_step("remove_punctuation")
@requires_str
def remove_punctuation(
    text: str,
    keep_emojis: bool = True,
) -> str:
    """
    Remove punctuation and symbols, optionally preserving emojis.

    Apostrophes are deleted. Other punctuation and symbols are
    replaced with spaces, then whitespace is normalized.

    Example:
        >>> remove_punctuation("Stop-words, don't!! 😊")
        'Stop words dont 😊'
        >>> remove_punctuation("Hello 😊!", keep_emojis=False)
        'Hello'
    """
    if not isinstance(keep_emojis, bool):
        raise TypeError(
            f"expected bool for keep_emojis, got {type(keep_emojis).__name__}"
        )

    result = []

    for char in text:
        if char in ("'", "’"):
            continue

        if keep_emojis and (
            is_emoji(char)
            or char in ("\u200d", "\ufe0f")
        ):
            result.append(char)
            continue

        if not keep_emojis and (
            is_emoji(char)
            or char in ("\u200d", "\ufe0f")
        ):
            result.append(" ")
            continue

        category = unicodedata.category(char)

        if category.startswith(("P", "S")):
            result.append(" ")
        else:
            result.append(char)

    return normalize_whitespace("".join(result))

@register_step("normalize_repeating_chars")
@requires_str
def normalize_repeating_chars(
    text: str,
    keep: int = 1,
) -> str:
    """
    Reduce sequences of three or more repeated letters.

    Double letters are preserved.

    Example:
        >>> normalize_repeating_chars("Soooo happy")
        'So happy'
        >>> normalize_repeating_chars("Soooo happy", keep=2)
        'Soo happy'
    """
    if not isinstance(keep, int) or isinstance(keep, bool) or keep < 1:
        raise ValueError("keep must be a positive integer")

    def replace_match(match: re.Match[str]) -> str:
        repeated_text = match.group(0)
        char = match.group(1)
        return char * min(keep, len(repeated_text))

    return REPEATED_LETTERS_PATTERN.sub(
        replace_match,
        text,
    )

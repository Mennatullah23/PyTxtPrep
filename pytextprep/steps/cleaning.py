import re
import unicodedata
from functools import wraps
from typing import Callable, TypeVar


F = TypeVar("F", bound=Callable)


def requires_str(func: F) -> F:
    @wraps(func)
    def wrapper(text: str, *args, **kwargs):
        if not isinstance(text, str):
            raise TypeError(
                f"expected str, got {type(text).__name__}"
            )
        return func(text, *args, **kwargs)
    return wrapper  # type: ignore[return-value]


def is_emoji(char: str) -> bool:
    if len(char) != 1:
        return False

    code_point = ord(char)

    return (
        0x1F300 <= code_point <= 0x1FAFF
        or 0x1F1E6 <= code_point <= 0x1F1FF
        or 0x2600 <= code_point <= 0x27BF )


# Compile regular expressions once when the module is imported.
URL_PATTERN = re.compile(
    r"\b(?:https?://|www\.)[^\s<>()]*[^\s<>().,!?;:)]",
    re.IGNORECASE,
)

EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

REPEATED_LETTERS_PATTERN = re.compile(r"([^\W\d_])\1{2,}")


@requires_str
def lowercase(text: str) -> str:
    return text.casefold()


@requires_str
def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


@requires_str
def remove_urls(text: str, replace_with: str = "") -> str:

    cleaned_text = URL_PATTERN.sub(replace_with, text)
    return normalize_whitespace(cleaned_text)


@requires_str
def remove_emails(text: str, replace_with: str = "") -> str:
    cleaned_text = EMAIL_PATTERN.sub(replace_with, text)
    return normalize_whitespace(cleaned_text)


@requires_str
def remove_punctuation(text: str, keep_emojis: bool = True) -> str:
 
    result = []
    for char in text:
        # The project specification requires apostrophes to be deleted.
        if char in ("'", "’"):
            continue

        # Preserve emoji characters and the joiner/variation selector
        # used in some multi-code-point emoji sequences.
        if keep_emojis and (
            is_emoji(char) or char in ("\u200d", "\ufe0f")
        ):
            result.append(char)
            continue

        # Remove emoji characters when keep_emojis is False.
        if not keep_emojis and (
            is_emoji(char) or char in ("\u200d", "\ufe0f")
        ):
            continue

        category = unicodedata.category(char)

        if category.startswith(("P", "S")):
            result.append(" ")
        else:
            result.append(char)

    return normalize_whitespace("".join(result))


@requires_str
def normalize_repeating_chars(text: str, keep: int = 1) -> str:
   
    if not isinstance(keep, int) or isinstance(keep, bool) or keep < 1:
        raise ValueError("keep must be a positive integer")

    def replace_match(match: re.Match) -> str:
        repeated_text = match.group(0)
        char = match.group(1)
        return char * min(keep, len(repeated_text))

    return REPEATED_LETTERS_PATTERN.sub(replace_match, text)

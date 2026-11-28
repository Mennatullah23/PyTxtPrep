
import re

from pytextprep.steps.cleaning import requires_str


# Match words while preserving internal apostrophes and hyphens.
WORD_PATTERN = re.compile(
    r"[^\W_]+(?:['\u2019-][^\W_]+)*",
    re.UNICODE
)


# Common abbreviations that should not end a sentence.
ABBREVIATIONS = {
    "mr.", "mrs.", "ms.", "dr.", "prof.",
    "sr.", "jr.", "e.g.", "i.e.", "etc.",
    "vs.", "u.s.", "u.k."
}


# Compile abbreviation patterns once.
ABBREVIATION_PATTERNS = [
    re.compile(re.escape(abbreviation), re.IGNORECASE)
    for abbreviation in sorted(
        ABBREVIATIONS,
        key=len,
        reverse=True
    )
]


# Detect sentence boundaries.
SENTENCE_PATTERN = re.compile(
    r"(?<=[.!?])\s+(?=[A-Z0-9])"
)


# Protect decimal points.
DECIMAL_PATTERN = re.compile(
    r"(?<=\d)\.(?=\d)"
)


@requires_str
def word_tokenize(text: str) -> list[str]:
    """
    Split text into words while preserving internal apostrophes
    and hyphens.

    Example:
        >>> word_tokenize("I don't like ice-cream.")
        ['I', "don't", 'like', 'ice-cream']
    """
    if not text:
        return []

    return WORD_PATTERN.findall(text)


@requires_str
def sent_tokenize(text: str) -> list[str]:
    """
    Split text into sentences while protecting common
    abbreviations and decimal numbers.

    Example:
        >>> sent_tokenize("Hello! Dr. Smith is here.")
        ['Hello!', 'Dr. Smith is here.']
    """
    if not text.strip():
        return []

    protected_text = text
    placeholders: dict[str, str] = {}

    # Protect abbreviations while preserving their original case.
    for index, pattern in enumerate(ABBREVIATION_PATTERNS):
        placeholder = f"ZZZABBR{index}ZZZ"

        def replace_match(match: re.Match[str]) -> str:
            unique_placeholder = f"{placeholder}_{len(placeholders)}"
            placeholders[unique_placeholder] = match.group(0)
            return unique_placeholder

        protected_text = pattern.sub(
            replace_match,
            protected_text
        )

    # Protect decimal points.
    protected_text = DECIMAL_PATTERN.sub(
        "ZZZDECIMALZZZ",
        protected_text
    )

    # Split text into sentences.
    sentences = SENTENCE_PATTERN.split(protected_text)

    result = []

    for sentence in sentences:

        # Restore abbreviations with their original capitalization.
        for placeholder, original in placeholders.items():
            sentence = sentence.replace(
                placeholder,
                original
            )

        # Restore decimal points.
        sentence = sentence.replace(
            "ZZZDECIMALZZZ",
            "."
        )

        sentence = sentence.strip()

        if sentence:
            result.append(sentence)

    return result


import re
from pytextprep.registry import register_step
from pytextprep.steps.cleaning import requires_str


# Match words while preserving internal apostrophes and hyphens.
WORD_PATTERN = re.compile(
    r"[^\W_]+(?:['’\-][^\W_]+)*",
    re.UNICODE
)

# Common abbreviations
ABBREVIATIONS = {
    "mr.", "mrs.", "ms.", "dr.", "prof.",
    "sr.", "jr.", "e.g.", "i.e.", "etc.",
    "vs.", "u.s.", "u.k."
}

# Detect sentence boundaries.
SENTENCE_PATTERN = re.compile(
    r"(?<=[.!?])\s+(?=[A-Z0-9])"
)


@register_step("word_tokenize")
@requires_str
def word_tokenize(text: str) -> list[str]:
    
    if not text:
        return []

    return WORD_PATTERN.findall(text)


@register_step("sent_tokenize")
@requires_str
def sent_tokenize(text: str) -> list[str]:
    
    if not text.strip():
        return []

    protected_text = text
    placeholders = {}

    # Protect common abbreviations.
    for index, abbreviation in enumerate(
        sorted(ABBREVIATIONS, key=len, reverse=True)
    ):
        placeholder = f"ABBRPLACEHOLDER{index}XYZ"

        pattern = re.compile(
            re.escape(abbreviation),
            re.IGNORECASE
        )

        protected_text, count = pattern.subn(
            placeholder,
            protected_text
        )

        if count:
            placeholders[placeholder] = abbreviation

    # Protect decimal points
    protected_text = re.sub(
        r"(?<=\d)\.(?=\d)",
        "DECIMALPLACEHOLDERXYZ",
        protected_text
    )

    # Split text into sentences.
    sentences = SENTENCE_PATTERN.split(protected_text)

    result = []

    for sentence in sentences:
        # Restore abbreviations.
        for placeholder, original in placeholders.items():
            sentence = sentence.replace(
                placeholder,
                original
            )

        # Restore decimal points.
        sentence = sentence.replace(
            "DECIMALPLACEHOLDERXYZ",
            "."
        )

        sentence = sentence.strip()

        if sentence:
            result.append(sentence)

    return result

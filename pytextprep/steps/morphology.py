
import re

from pytextprep.registry import register_step
from pytextprep.steps.cleaning import requires_str


# Match English alphabetic words without removing punctuation
WORD_PATTERN = re.compile(r"[^\W\d_]+", re.UNICODE)


# Common English irregular lemmas
IRREGULAR_LEMMAS = {
    "children": "child",
    "men": "man",
    "women": "woman",
    "mice": "mouse",
    "feet": "foot",
    "teeth": "tooth",
    "geese": "goose",
    "people": "person",
    "went": "go",
    "gone": "go",
    "was": "be",
    "were": "be",
    "is": "be",
    "are": "be",
    "am": "be",
    "better": "good",
    "best": "good",
}


# Words that should not be changed by the final -s rule
UNCHANGED_WORDS = {
    "this",
    "his",
    "its",
    "news",
    "series",
    "species",
}


def _preserve_case(original: str, lemma: str) -> str:
    """Preserve the original word's capitalization."""
    if original.isupper():
        return lemma.upper()

    if original.istitle():
        return lemma.capitalize()

    return lemma


def _lemmatize_word(word: str) -> str:
    """Convert one English word to its base form."""
    lower_word = word.casefold()

    # Check irregular forms first
    if lower_word in IRREGULAR_LEMMAS:
        return _preserve_case(
            word,
            IRREGULAR_LEMMAS[lower_word]
        )

    # Keep known unchanged words
    if lower_word in UNCHANGED_WORDS:
        return word

    # Rule 1: -ies -> -y
    # Example: studies -> study
    if len(lower_word) > 3 and lower_word.endswith("ies"):
        lemma = lower_word[:-3] + "y"
        return _preserve_case(word, lemma)

    # Rule 2: -es after s, x, z, ch, sh
    # Examples: boxes -> box, watches -> watch
    if lower_word.endswith(("ses", "xes", "zes", "ches", "shes")):
        lemma = lower_word[:-2]
        return _preserve_case(word, lemma)

    # Rule 3: remove final -s
    # Do not remove it from -ss, -us, or -is endings
    if (
        len(lower_word) > 2
        and lower_word.endswith("s")
        and not lower_word.endswith(("ss", "us", "is"))
    ):
        lemma = lower_word[:-1]
        return _preserve_case(word, lemma)

    return word


@register_step("lemmatize")
@requires_str
def lemmatize(text: str) -> str:
    """
    Convert common English irregular words and plural nouns
    to their base forms using lightweight rules.

    This is a rule-based lemmatizer, not a full linguistic
    lemmatization engine.

    Example:
        >>> lemmatize("Children are playing with boxes")
        'Child be playing with box'

        >>> lemmatize("The studies are interesting")
        'The study be interesting'
    """
    if not text:
        return ""

    return WORD_PATTERN.sub(
        lambda match: _lemmatize_word(match.group(0)),
        text
    )

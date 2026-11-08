
import re
from pytextprep.registry import register_step


# Arabic diacritics (Tashkeel)
ARABIC_DIACRITICS = re.compile(
    r"[\u064B-\u065F\u0670]"
)

# Common Arabic letter variations
ARABIC_NORMALIZATION_MAP = str.maketrans({
    "أ": "ا",
    "إ": "ا",
    "آ": "ا",
    "ٱ": "ا",
    "ى": "ي",
})


@register_step("normalize_arabic")
def normalize_arabic(text: str) -> str:
    """
    Normalize Arabic text by:
    - Removing Tashkeel.
    - Removing Tatweel.
    - Normalizing common Arabic letter variations.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    # Remove diacritics
    text = ARABIC_DIACRITICS.sub("", text)

    # Remove Tatweel
    text = text.replace("\u0640", "")

    # Normalize Arabic letters
    text = text.translate(ARABIC_NORMALIZATION_MAP)

    return text


# Common English irregular lemmas
IRREGULAR_LEMMAS = {
    "children": "child",
    "men": "man",
    "women": "woman",
    "mice": "mouse",
    "feet": "foot",
    "teeth": "tooth",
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


@register_step("lemmatize")
def lemmatize(word: str) -> str:
    """
    Convert common English words to their base forms.

    This is a lightweight rule-based lemmatizer,
    not a full linguistic lemmatization engine.
    """

    if not isinstance(word, str):
        raise TypeError("word must be a string")

    if not word:
        return word

    lower_word = word.lower()

    # Check irregular forms
    if lower_word in IRREGULAR_LEMMAS:
        return IRREGULAR_LEMMAS[lower_word]

    return lower_word

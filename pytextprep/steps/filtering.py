import re
from functools import lru_cache
from importlib.resources import files

from pytextprep.registry import register_step
from pytextprep.steps.cleaning import requires_str
from pytextprep.steps.tokenize import word_tokenize


@lru_cache(maxsize=1)
def _load_stopwords() -> set[str]:
 
    resource = files("pytextprep.resources").joinpath("stopwords_en.txt")

    content = resource.read_text(encoding="utf-8")

    return {
        word.strip().casefold()
        for word in content.splitlines()
        if word.strip()
    }


@lru_cache(maxsize=1)
def _load_contractions() -> dict[str, str]:
    
    resource = files("pytextprep.resources").joinpath(
        "contractions_en.tsv"
    )

    content = resource.read_text(encoding="utf-8")

    contractions = {}

    for line in content.splitlines():
        if not line.strip():
            continue

        parts = line.split("\t", maxsplit=1)

        if len(parts) == 2:
            contraction, expansion = parts

            contractions[contraction.strip().casefold()] = (
                expansion.strip()
            )

    return contractions


@register_step("remove_stopwords")
@requires_str
def remove_stopwords(
    text: str,
    custom_words: list[str] | None = None,
    extra_only: bool = False,
) -> str:
    
    if not text.strip():
        return ""

    built_in_words = _load_stopwords()

    custom_set = {
        word.casefold()
        for word in (custom_words or [])
    }

    if extra_only:
        words_to_remove = custom_set
    else:
        words_to_remove = built_in_words | custom_set

    # Always preserve negation words.
    words_to_remove -= {"not", "no", "nor"}

    tokens = word_tokenize(text)

    filtered_tokens = [
        token
        for token in tokens
        if token.casefold() not in words_to_remove
    ]

    return " ".join(filtered_tokens)


@register_step("expand_contractions")
@requires_str
def expand_contractions(text: str) -> str:
    

    contractions = _load_contractions()

    pattern = re.compile(
        r"\b[\w]+(?:['’][\w]+)+\b",
        flags=re.UNICODE,
    )

    def replace_match(match: re.Match[str]) -> str:
        original = match.group(0)

        normalized = original.replace("’", "'").casefold()

        expansion = contractions.get(normalized)

        if expansion is None:
            return original

        if original[0].isupper():
            expansion = expansion[0].upper() + expansion[1:]

        return expansion

    return pattern.sub(replace_match, text)

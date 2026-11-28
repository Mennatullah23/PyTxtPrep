
"""PyTextPrep: A lightweight text preprocessing library."""

from .steps.cleaning import (
    lowercase,
    normalize_whitespace,
    remove_urls,
    remove_emails,
    is_emoji,
    remove_punctuation,
    normalize_repeating_chars,
)

from .steps.filtering import (
    remove_stopwords,
    expand_contractions,
)

from .steps.tokenize import (
    word_tokenize,
    sent_tokenize,
)

from .steps.morphology import (
    lemmatize,
)

from .steps.ngrams import (
    ngrams,
    char_ngrams,
)

from .registry import available_steps

from .pipeline import Pipeline


__version__ = "1.0.0"

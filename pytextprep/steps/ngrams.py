
def ngrams(tokens: list[str], n: int) -> list[tuple[str, ...]]:
    """
    Generate consecutive groups of n tokens.

    Args:
        tokens: A list of words or tokens.
        n: The number of tokens in each group.

    Returns:
        A list of tuples containing consecutive tokens.

    Example:
        >>> ngrams(["I", "love", "Python"], 2)
        [('I', 'love'), ('love', 'Python')]

        >>> ngrams(["I", "love", "Python"], 3)
        [('I', 'love', 'Python')]
    """
    if not isinstance(tokens, list):
        raise TypeError(
            f"expected list, got {type(tokens).__name__}"
        )

    if not all(isinstance(token, str) for token in tokens):
        raise TypeError("all tokens must be strings")

    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(
            f"expected int for n, got {type(n).__name__}"
        )

    if n < 1:
        raise ValueError("n must be greater than or equal to 1")

    if not tokens or n > len(tokens):
        return []

    return [
        tuple(tokens[index:index + n])
        for index in range(len(tokens) - n + 1)
    ]


def char_ngrams(word: str, n: int) -> list[str]:
    """
    Generate consecutive character groups of length n.

    Args:
        word: The input word.
        n: The number of characters in each group.

    Returns:
        A list of character groups.

    Example:
        >>> char_ngrams("hello", 2)
        ['he', 'el', 'll', 'lo']

        >>> char_ngrams("hello", 3)
        ['hel', 'ell', 'llo']
    """
    if not isinstance(word, str):
        raise TypeError(
            f"expected str, got {type(word).__name__}"
        )

    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(
            f"expected int for n, got {type(n).__name__}"
        )

    if n < 1:
        raise ValueError("n must be greater than or equal to 1")

    if not word or n > len(word):
        return []

    return [
        word[index:index + n]
        for index in range(len(word) - n + 1)
    ]

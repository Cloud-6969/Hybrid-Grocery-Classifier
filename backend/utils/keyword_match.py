"""Substring based keyword matching shared by the text classifiers."""

from typing import Mapping, Optional, Tuple, Union

NO_MATCH: Tuple[None, None, None] = (None, None, None)

# A keyword maps either to a category or to an explicit (product, category) pair.
KeywordValue = Union[str, Tuple[str, str]]


def match_keyword(
    text: str,
    keywords: Mapping[str, KeywordValue],
    confidence: float,
    longest_first: bool = False,
) -> Tuple[Optional[str], Optional[str], Optional[float]]:
    """Return ``(product, category, confidence)`` for the first keyword in ``text``.

    When a keyword maps to a plain category string the keyword itself is title
    cased and used as the product name. ``longest_first`` matches the most
    specific ("good day" before "day") keyword.
    """
    if not text:
        return NO_MATCH

    text = text.lower().strip()
    candidates = keywords
    if longest_first:
        candidates = sorted(keywords, key=len, reverse=True)

    for keyword in candidates:
        if keyword in text:
            value = keywords[keyword]
            if isinstance(value, tuple):
                product, category = value
            else:
                product, category = keyword.title(), value
            return product, category, confidence

    return NO_MATCH

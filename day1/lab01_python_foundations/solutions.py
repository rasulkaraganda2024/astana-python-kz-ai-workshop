"""Lab 01 reference solutions with Kazakh/Russian/English explanations."""

from __future__ import annotations

import re
import unicodedata

KAZAKH_SPECIFIC_LETTERS = ("ә", "і", "ң", "ғ", "ү", "ұ", "қ", "ө", "һ")
_TOKEN_RE = re.compile(r"[^\W\d_]+", flags=re.UNICODE)


def normalize_kazakh_text(text: str) -> str:
    """NFC-normalize Unicode text and collapse repeated whitespace."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return " ".join(unicodedata.normalize("NFC", text).split())


def count_kazakh_specific_letters(text: str) -> dict[str, int]:
    """Return frequency dict for the 9 Kazakh-specific Cyrillic letters."""
    lowered = normalize_kazakh_text(text).lower()
    return {letter: lowered.count(letter) for letter in KAZAKH_SPECIFIC_LETTERS}


def extract_unique_tokens(text: str, min_length: int = 2) -> list[str]:
    """Extract sorted unique word tokens using Unicode-aware regex."""
    if min_length < 1:
        raise ValueError("min_length must be >= 1")
    lowered = normalize_kazakh_text(text).lower()
    return sorted({tok for tok in _TOKEN_RE.findall(lowered) if len(tok) >= min_length})

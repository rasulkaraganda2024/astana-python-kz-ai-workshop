"""Lab 01 starter exercises for Astana Python & Open Kazakh AI Workshop.

Participants complete these functions during Day 1 (10:30 - 13:15).
Reference implementations are provided in ``solutions.py``.
"""

from __future__ import annotations

import re
import unicodedata

KAZAKH_SPECIFIC_LETTERS = ("ә", "і", "ң", "ғ", "ү", "ұ", "қ", "ө", "һ")
_TOKEN_RE = re.compile(r"[^\W\d_]+", flags=re.UNICODE)


def normalize_kazakh_text(text: str) -> str:
    """Normalize whitespace and Unicode NFC form while preserving Kazakh letters."""
    nfc = unicodedata.normalize("NFC", text)
    return " ".join(nfc.split())


def count_kazakh_specific_letters(text: str) -> dict[str, int]:
    """Count occurrences of the 9 Kazakh-specific Cyrillic letters (case-insensitive)."""
    lowered = unicodedata.normalize("NFC", text).lower()
    return {letter: lowered.count(letter) for letter in KAZAKH_SPECIFIC_LETTERS}


def extract_unique_tokens(text: str, min_length: int = 2) -> list[str]:
    """Return sorted unique alphabetic tokens of length >= min_length in lowercase."""
    normalized = normalize_kazakh_text(text).lower()
    tokens = {tok for tok in _TOKEN_RE.findall(normalized) if len(tok) >= min_length}
    return sorted(tokens)

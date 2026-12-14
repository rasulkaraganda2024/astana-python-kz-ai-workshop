"""Lab 03: Bilingual KZ/RU text analysis CLI tool using argparse."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

KAZAKH_ONLY_CHARS = set("әіңғүұқөһ")
_WORD_RE = re.compile(r"[^\W\d_]+", flags=re.UNICODE)


def analyze_text(text: str) -> dict[str, object]:
    """Compute token counts, character counts, and Kazakh script indicators."""
    normalized = " ".join(unicodedata.normalize("NFC", text).split())
    words = _WORD_RE.findall(normalized.lower())
    kazakh_char_hits = sum(1 for ch in normalized.lower() if ch in KAZAKH_ONLY_CHARS)
    return {
        "char_count": len(normalized),
        "word_count": len(words),
        "unique_word_count": len(set(words)),
        "kazakh_specific_chars": kazakh_char_hits,
        "contains_kazakh_script": kazakh_char_hits > 0,
        "top_tokens": sorted(set(words))[:10],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze Kazakh/Russian/English text and output structured JSON."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", type=str, help="Inline UTF-8 text to analyze.")
    group.add_argument("--file", type=Path, help="Path to a UTF-8 text file.")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.file is not None:
        raw_text = args.file.read_text(encoding="utf-8")
    else:
        raw_text = args.text
    report = analyze_text(raw_text)
    indent = 2 if args.pretty else None
    print(json.dumps(report, ensure_ascii=False, indent=indent))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())

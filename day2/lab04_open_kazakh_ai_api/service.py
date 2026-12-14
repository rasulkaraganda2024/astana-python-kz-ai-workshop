"""Lab 04: Pure-Python inverted-index retrieval & Kazakh NLP preprocessing."""

from __future__ import annotations

import json
import re
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

_TOKEN_RE = re.compile(r"[^\W\d_]+", flags=re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Normalize NFC and extract lowercase alphabetic tokens."""
    normalized = unicodedata.normalize("NFC", text).lower()
    return _TOKEN_RE.findall(normalized)


@dataclass(frozen=True)
class CorpusDocument:
    id: str
    lang: str
    title: str
    body: str


class BilingualCorpusIndex:
    """Lightweight in-memory inverted index for Kazakh/Russian/English documents."""

    def __init__(self, documents: list[CorpusDocument]) -> None:
        self._docs: dict[str, CorpusDocument] = {doc.id: doc for doc in documents}
        self._index: dict[str, set[str]] = defaultdict(set)
        for doc in documents:
            for token in tokenize(f"{doc.title} {doc.body}"):
                self._index[token].add(doc.id)

    @classmethod
    def from_json_file(cls, path: str | Path) -> BilingualCorpusIndex:
        raw_items = json.loads(Path(path).read_text(encoding="utf-8"))
        docs = [CorpusDocument(**item) for item in raw_items]
        return cls(docs)

    def search(self, query: str, lang: str | None = None, limit: int = 5) -> list[dict[str, object]]:
        """Rank documents by token overlap with optional language filter."""
        query_tokens = set(tokenize(query))
        if not query_tokens:
            return []

        scores: dict[str, int] = defaultdict(int)
        for token in query_tokens:
            for doc_id in self._index.get(token, set()):
                scores[doc_id] += 1

        results: list[dict[str, object]] = []
        for doc_id, score in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0])):
            doc = self._docs[doc_id]
            if lang and doc.lang != lang:
                continue
            results.append(
                {
                    "id": doc.id,
                    "lang": doc.lang,
                    "title": doc.title,
                    "score": score,
                }
            )
            if len(results) >= limit:
                break
        return results

"""Optional FastAPI wrapper around BilingualCorpusIndex for Lab 04."""

from __future__ import annotations

from pathlib import Path

from day2.lab04_open_kazakh_ai_api.service import BilingualCorpusIndex

CORPUS_PATH = Path(__file__).parent / "sample_corpus.json"
index = BilingualCorpusIndex.from_json_file(CORPUS_PATH)

try:
    from fastapi import FastAPI, Query
except ImportError:  # pragma: no cover - optional dependency
    app = None
else:
    app = FastAPI(title="Astana Open Kazakh AI Search API", version="1.0.0")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/search")
    def search(
        q: str = Query(..., min_length=1),
        lang: str | None = Query(default=None),
        limit: int = Query(default=5, ge=1, le=20),
    ) -> dict[str, object]:
        return {"query": q, "results": index.search(q, lang=lang, limit=limit)}

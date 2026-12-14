# Lab 04: Open Kazakh AI Microservices & Retrieval Pipeline (2 Hours)

**Мақсаты (KK):** Қазақша-орысша білім қоры бойынша кері индекс (inverted index) құрып, FastAPI микросервисі арқылы іздеу API-ін іске қосу.  
**Цель (RU):** Реализовать поиск по инвертированному индексу для казахско-русского корпуса и обернуть его в FastAPI-роутер.

## Tasks
1. Inspect `sample_corpus.json` and pure retrieval helpers in `service.py`.
2. Run core retrieval tests (zero external dependencies):
   ```bash
   python -m unittest day2/lab04_open_kazakh_ai_api/test_service.py -v
   ```
3. Optional HTTP mode (after `pip install fastapi uvicorn`):
   ```bash
   uvicorn day2.lab04_open_kazakh_ai_api.app:app --reload
   ```

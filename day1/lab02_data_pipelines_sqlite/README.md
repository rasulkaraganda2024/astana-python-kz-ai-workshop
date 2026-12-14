# Lab 02: Open Data Pipelines with `sqlite3` & FTS5 (2 Hours)

**Мақсаты (KK):** CSV форматындағы қазақша-орысша-ағылшынша IT терминологиясын `sqlite3` және FTS5 толық мәтіндік индексіне жүктеу.  
**Цель (RU):** Построить локальный пайплайн загрузки двуязычных терминов (CSV) в `sqlite3` с полнотекстовым поиском FTS5.

## Tasks
1. Explore `sample_kazakh_terms.csv` (16 Python & AI terms in EN / KK / RU).
2. Run `pipeline.py` to build an in-memory or file-backed SQLite FTS5 index and search terms.
3. Verify all pipeline tests:
   ```bash
   python -m unittest day1/lab02_data_pipelines_sqlite/test_pipeline.py -v
   ```

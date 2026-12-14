# Lab 01: Python Foundations & Kazakh UTF-8 Text Processing (2.5 Hours)

**Мақсаты (KK):** Python 3.12+ ортасын баптау, қазақша кириллица әріптерімен (Ә, І, Ң, Ғ, Ү, Ұ, Қ, Ө, Һ) дұрыс жұмыс істеу және `unittest` / `pytest` тесттерін жазу.  
**Цель (RU):** Настроить окружение Python 3.12+, освоить нормализацию казахского текста в UTF-8 и написание модульных тестов.

## Tasks
1. Inspect `exercises.py` and implement:
   - `normalize_kazakh_text(text: str) -> str`
   - `count_kazakh_specific_letters(text: str) -> dict[str, int]`
   - `extract_unique_tokens(text: str, min_length: int = 2) -> list[str]`
2. Compare your implementation against `solutions.py` after writing your own code.
3. Run the automated test suite:
   ```bash
   python -m unittest day1/lab01_python_foundations/test_exercises.py -v
   ```

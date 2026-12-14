# Astana Python & Open Kazakh AI Workshop (May 15–16, 2027)

[![License: MIT & CC BY-SA 4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY--SA%204.0-emerald.svg)](./LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/)

Open-source, bilingual (**Kazakh & Russian**, with English technical documentation) hands-on curriculum for the **Astana Python & Open Kazakh AI Workshop** (May 15–16, 2027, Astana, Kazakhstan + Free Livestream).

- **Workshop Portal:** [bagaopt.kz/python-workshop/](https://bagaopt.kz/python-workshop/)
- **Free Registration:** [bagaopt.kz/python-workshop/register/](https://bagaopt.kz/python-workshop/register/)
- **Detailed 2-Day Schedule (12 Hours Hands-On):** [bagaopt.kz/python-workshop/schedule/](https://bagaopt.kz/python-workshop/schedule/)
- **Code of Conduct:** [bagaopt.kz/code-of-conduct](https://bagaopt.kz/code-of-conduct)

---

## Curriculum Overview (12 Hours Hands-On Coding)

| Day | Lab | Topics & Practical Skills | Folder |
|---|---|---|---|
| **Day 1 (6h)** | **Lab 01** | Python 3.12+ Foundations, UTF-8 Kazakh Cyrillic normalization, type hints, `pytest` / `unittest` | [`day1/lab01_python_foundations/`](./day1/lab01_python_foundations/) |
| **Day 1 (6h)** | **Lab 02** | Open Data Pipelines with `csv`, `sqlite3`, and `FTS5` bilingual search (KZ/RU/EN) | [`day1/lab02_data_pipelines_sqlite/`](./day1/lab02_data_pipelines_sqlite/) |
| **Day 2 (6h)** | **Lab 03** | Production CLI Automation (`argparse`, JSON reporting, Kazakh/Russian corpus statistics) | [`day2/lab03_cli_automation/`](./day2/lab03_cli_automation/) |
| **Day 2 (6h)** | **Lab 04** | Open Kazakh AI Microservices (tokenization, inverted-index retrieval, FastAPI router) | [`day2/lab04_open_kazakh_ai_api/`](./day2/lab04_open_kazakh_ai_api/) |

---

## Quickstart & Running Tests

All core labs use Python 3.12+ standard library modules so participants can run everything immediately even on low-bandwidth connections, with optional `pytest` and `fastapi` support.

```bash
git clone https://github.com/rasulkaraganda2024/astana-python-kz-ai-workshop.git
cd astana-python-kz-ai-workshop

# Option A: Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Option B: Run all automated lab tests (standard library or pytest)
python -m unittest discover -s . -p "test_*.py" -v
# Or with pytest:
pytest -v
```

---

## Teaching & Mentoring Approach

- **Target Attendance:** 60+ in-person learners in Astana + 300+ online livestream viewers, with >=50% priority seats for women in tech and regional Kazakhstani university students.
- **Mentor Ratio:** 10:1 (6 mentors for 60 in-person attendees).
- **Languages:** Live instruction in Kazakh and Russian; code comments, docstrings, and exercise prompts in English, Kazakh (қазақша), and Russian (русский).
- **Licensing:** All Python source code and tests are licensed under the **MIT License**; all slide decks, exercise handouts, and video tutorials are licensed under **CC BY-SA 4.0**.

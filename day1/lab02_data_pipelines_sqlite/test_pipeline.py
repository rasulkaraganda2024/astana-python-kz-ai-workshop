import unittest
from pathlib import Path

from day1.lab02_data_pipelines_sqlite.pipeline import (
    create_terms_db,
    load_csv_into_db,
    search_terms,
)

SAMPLE_CSV = Path(__file__).parent / "sample_kazakh_terms.csv"


class TestLab02DataPipeline(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = create_terms_db(":memory:")
        self.inserted = load_csv_into_db(self.conn, SAMPLE_CSV)

    def tearDown(self) -> None:
        self.conn.close()

    def test_loads_all_terms(self) -> None:
        self.assertGreaterEqual(self.inserted, 15)

    def test_search_kazakh_and_english(self) -> None:
        kk_hits = search_terms(self.conn, "жасанды")
        self.assertTrue(any(h["term_en"] == "artificial intelligence" for h in kk_hits))

        ru_hits = search_terms(self.conn, "токенизация")
        self.assertTrue(any(h["term_kk"] == "токендеу" for h in ru_hits))

        en_hits = search_terms(self.conn, "sqlite OR database")
        self.assertTrue(any(h["term_en"] == "database index" for h in en_hits))


if __name__ == "__main__":
    unittest.main()

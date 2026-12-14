import unittest
from pathlib import Path

from day2.lab04_open_kazakh_ai_api.service import BilingualCorpusIndex, tokenize

SAMPLE_CORPUS = Path(__file__).parent / "sample_corpus.json"


class TestLab04OpenKazakhAI(unittest.TestCase):
    def setUp(self) -> None:
        self.index = BilingualCorpusIndex.from_json_file(SAMPLE_CORPUS)

    def test_tokenize_kazakh(self) -> None:
        self.assertEqual(tokenize("Қазақша Python 3.12!"), ["қазақша", "python"])

    def test_search_kazakh_documents(self) -> None:
        hits = self.index.search("қазақша іздеу")
        self.assertGreaterEqual(len(hits), 1)
        self.assertEqual(hits[0]["id"], "doc-1")

    def test_search_with_lang_filter(self) -> None:
        hits = self.index.search("тесты API", lang="ru")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["id"], "doc-3")


if __name__ == "__main__":
    unittest.main()

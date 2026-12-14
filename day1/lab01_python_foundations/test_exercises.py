import unittest

from day1.lab01_python_foundations.exercises import (
    count_kazakh_specific_letters,
    extract_unique_tokens,
    normalize_kazakh_text,
)
from day1.lab01_python_foundations.solutions import (
    count_kazakh_specific_letters as sol_count,
    extract_unique_tokens as sol_tokens,
    normalize_kazakh_text as sol_norm,
)


class TestLab01PythonFoundations(unittest.TestCase):
    def test_normalize_kazakh_text(self) -> None:
        raw = "  Астана   Python   және   Жасанды   Интеллект \n\t шеберханасы  "
        expected = "Астана Python және Жасанды Интеллект шеберханасы"
        self.assertEqual(normalize_kazakh_text(raw), expected)
        self.assertEqual(sol_norm(raw), expected)

    def test_count_kazakh_specific_letters(self) -> None:
        sample = "Қазақстан ғылымы мен өнері: Әсем, Іңкәр, Ұлытау, Үміт, Жиһаз."
        counts = count_kazakh_specific_letters(sample)
        self.assertEqual(counts["қ"], 2)
        self.assertEqual(counts["ә"], 2)
        self.assertEqual(counts["і"], 3)
        self.assertEqual(counts["ң"], 1)
        self.assertEqual(counts["ғ"], 1)
        self.assertEqual(counts["ү"], 1)
        self.assertEqual(counts["ұ"], 1)
        self.assertEqual(counts["ө"], 1)
        self.assertEqual(counts["һ"], 1)
        self.assertEqual(counts, sol_count(sample))

    def test_extract_unique_tokens(self) -> None:
        sample = "Python 3.12, Астана! Қазақша код және Python деректер ағыны."
        tokens = extract_unique_tokens(sample, min_length=3)
        self.assertEqual(
            tokens,
            sorted(["python", "астана", "ағыны", "деректер", "және", "код", "қазақша"]),
        )
        self.assertEqual(tokens, sol_tokens(sample, min_length=3))


if __name__ == "__main__":
    unittest.main()

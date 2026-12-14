import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

from day2.lab03_cli_automation.kz_text_cli import analyze_text

CLI_SCRIPT = Path(__file__).parent / "kz_text_cli.py"


class TestLab03CLI(unittest.TestCase):
    def test_analyze_text_kazakh(self) -> None:
        result = analyze_text("Қазақстан мен Астанада Python үйренеміз!")
        self.assertEqual(result["word_count"], 5)
        self.assertTrue(result["contains_kazakh_script"])
        self.assertGreaterEqual(result["kazakh_specific_chars"], 3)

    def test_cli_subprocess_json(self) -> None:
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        proc = subprocess.run(
            [sys.executable, str(CLI_SCRIPT), "--text", "Астана Python және AI"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["word_count"], 4)
        self.assertTrue(payload["contains_kazakh_script"])


if __name__ == "__main__":
    unittest.main()

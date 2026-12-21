"""Keep the English gallery and its downloadable samples in sync."""
import re
import unittest
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "english"


class EnglishExamples(unittest.TestCase):
    def test_language_switches(self):
        for directory in (ROOT, ROOT / "examples"):
            with self.subTest(directory=directory):
                english = (directory / "README.md").read_text(encoding="utf-8")
                chinese = (directory / "README.zh-CN.md").read_text(encoding="utf-8")
                self.assertIn("README.zh-CN.md", english[:300])
                self.assertIn("README.md", chinese[:300])

    def test_downloads(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for stem, count in [
            ("slide-walkthrough", 15),
            ("exam-reference", 8),
            ("cheatsheet", 1),
            ("solutions", 8),
        ]:
            with self.subTest(document=stem):
                self.assertIn(f"examples/english/{stem}.pdf", readme)
                self.assertTrue((DEMO / f"{stem}.tex").is_file())
                pages = PdfReader(DEMO / f"{stem}.pdf").pages
                self.assertEqual(len(pages), count)
                for number, page in enumerate(pages, 1):
                    text = page.extract_text()
                    self.assertNotRegex(text, r"[\u4e00-\u9fff\ufffd]")
                    if stem == "slide-walkthrough":
                        self.assertIn(f"WALKTHROUGH{number}/15", re.sub(r"\s+", "", text))

    def test_solution_steps_and_reference_questions(self):
        solutions = (DEMO / "solutions.tex").read_text(encoding="utf-8")
        reference = (DEMO / "exam-reference.tex").read_text(encoding="utf-8")
        self.assertEqual(solutions.count(r"\fstep{"), 19)
        self.assertEqual(reference.count(r"\qa{"), 14)
        for code in ("L1", "P3"):
            self.assertIn("Side 1 / " + code, solutions)


if __name__ == "__main__":
    unittest.main()

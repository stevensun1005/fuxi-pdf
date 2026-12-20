"""Regression checks for the published formula-sheet demo (by topic + by question type + solutions)."""
from pathlib import Path
import subprocess
import sys
import unittest

from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / 'examples' / 'formula-sheet'
SHEETS = ['formula-sheet', 'formula-sheet_HL', 'formula-sheet-bytype', 'formula-sheet-bytype_HL']


class FormulaSheetDemoTests(unittest.TestCase):
    def test_each_sheet_is_one_landscape_letter_page(self):
        for name in SHEETS:
            reader = PdfReader(ROOT / f'{name}.pdf')
            self.assertEqual(len(reader.pages), 1, name)
            self.assertEqual(tuple(float(v) for v in reader.pages[0].mediabox), (0, 0, 792, 612), name)
            self.assertIn('CC BY-NC-SA 4.0', reader.pages[0].extract_text(), name)

    def test_highlighted_build_keeps_every_character_in_place(self):
        import pypdfium2 as pdfium

        def chars(path):
            page = pdfium.PdfDocument(str(path))[0]
            text = page.get_textpage()
            return [(text.get_text_range(i, 1), text.get_charbox(i)[:2])
                    for i in range(text.count_chars()) if text.get_text_range(i, 1).strip()]

        for name in ('formula-sheet', 'formula-sheet-bytype'):
            plain, highlighted = chars(ROOT / f'{name}.pdf'), chars(ROOT / f'{name}_HL.pdf')
            self.assertEqual([c for c, _ in plain], [c for c, _ in highlighted], name)
            # same layout: every character within 0.05 pt (the two box types round differently)
            shift = max(abs(p - h) for (_, a), (_, b) in zip(plain, highlighted) for p, h in zip(a, b))
            self.assertLess(shift, 0.05, name)

    def test_solutions_quote_both_sheets_at_the_printed_places(self):
        # Plain and highlighted builds share one layout, so every location must hold for both.
        for suffix in ('', '_HL'):
            result = subprocess.run(
                [sys.executable, str(REPO / 'scripts/check_sheet_formulas.py'),
                 str(ROOT / 'formula-sheet.tex'), str(ROOT / 'solutions.tex'),
                 '--sheet-pdf', str(ROOT / f'formula-sheet{suffix}.pdf'),
                 '--also-sheet', str(ROOT / 'formula-sheet-bytype.tex'), str(ROOT / f'formula-sheet-bytype{suffix}.pdf')],
                capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('PASS: 19 steps', result.stdout)
            self.assertNotIn('NOTE', result.stdout)


if __name__ == '__main__':
    unittest.main()

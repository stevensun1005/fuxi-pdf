"""Solutions must quote the formula sheet verbatim and point to where each formula is printed."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from check_sheet_formulas import inspect, norm  # noqa: E402

SHEET = (ROOT / 'assets/latex/formula-sheet.tex').read_text(encoding='utf-8')
SOLUTIONS = (ROOT / 'assets/latex/sheet-solutions.tex').read_text(encoding='utf-8')


def solution(location, formula):
    return [('s.tex', r'\begin{document}' + '\n' + rf'\fstep{{{location}}}{{{formula}}}')]


class SheetFormulaTests(unittest.TestCase):
    def test_bundled_templates_agree(self):
        errors, totals = inspect(SHEET, [('sheet-solutions.tex', SOLUTIONS)])
        self.assertEqual(errors, [])
        self.assertEqual(totals['steps'], 2)

    def test_spacing_fraction_style_and_highlight_wrappers_are_ignored(self):
        self.assertEqual(norm(r'\HL{\B{$s.e.(\h\mu)=\h\sigma\sqrt{\tfrac{1-f}{n}}$}}'),
                         norm(r'$s.e.(\h\mu) = \h\sigma\,\sqrt{\dfrac{1-f}{n}}$'))
        errors, _ = inspect(SHEET, solution('Side 1 / 第 1 栏 / SRSWOR: mean, total',
                                            r'$s.e.(\h\mu) = \h\sigma\sqrt{\dfrac{1-f}{n}}$'))
        self.assertEqual(errors, [])

    def test_underbrace_labels_are_annotations(self):
        sheet = r'\begin{document}\hd{Variance decomposition} \B{$\sigma^2\approx\underbrace{\sum W_h\sigma_h^2}_{\text{within}}+\underbrace{\sum W_h(\mu_h-\mu)^2}_{\text{between}}$}'
        for formula in [r'$\sigma^2\approx\sum W_h\sigma_h^2+\sum W_h(\mu_h-\mu)^2$',
                        r'$\sigma^2\approx\underbrace{\sum W_h\sigma_h^2}_{\text{within}}+\underbrace{\sum W_h(\mu_h-\mu)^2}_{\text{between}}$']:
            self.assertEqual(inspect(sheet, solution('Side 2 / 第 2 栏 / Variance decomposition', formula))[0], [])
        errors, _ = inspect(sheet, solution('Side 2 / 第 2 栏 / Variance decomposition', r'$\sigma^2\approx\sum W_h\sigma_h^2$'))
        self.assertEqual(errors, [])  # a leading fragment of a sheet line is still verbatim
        errors, _ = inspect(sheet, solution('Side 2 / 第 2 栏 / Variance decomposition', r'$\sigma^2=\sum W_h\sigma_h^2$'))
        self.assertTrue(any('not on the sheet verbatim' in e for e in errors))

    def test_rewritten_formula_fails(self):
        errors, _ = inspect(SHEET, solution('Side 1 / 第 1 栏 / SRSWOR: mean, total',
                                            r'$s.e.(\h\mu)=\h\sigma\sqrt{\tfrac{1}{n}}$'))
        self.assertTrue(any('not on the sheet verbatim' in e for e in errors))

    def test_location_needs_side_column_and_a_real_heading(self):
        formula = r'$f=\tfrac nN$'
        errors, _ = inspect(SHEET, solution('SRSWOR 那一栏', formula))
        self.assertTrue(any("lacks 'Side N" in e for e in errors))
        errors, _ = inspect(SHEET, solution('Side 1 / 第 1 栏 / Ratio estimation', formula))
        self.assertTrue(any('names no sheet heading' in e for e in errors))
        for label in ['Side 1 / 第 1 栏 / SRSWOR（第 1 行）', 'Side 1 / column 1 / Linearity',
                      'Side 1 / 第 1–2 栏 / SRSWOR: mean, total；Side 1 / 第 1 栏 / Bias / MSE / SE']:
            self.assertEqual(inspect(SHEET, solution(label, formula))[0], [], label)

    def test_comments_are_not_steps(self):
        text = r'\begin{document}' + '\n' + r'%% \fstep{位置}{原公式}'
        self.assertEqual(inspect(SHEET, [('s.tex', text)])[1]['steps'], 0)

    def test_side_and_column_are_checked_against_the_printed_sheet(self):
        from reportlab.pdfgen import canvas
        sheet = (r'\begin{document}\hd{Tests / CI (general)} $a=b$ \hd{SRSWOR: mean, total} $c=d$'
                 r'\hd{Stratified sample size} $e=f$')
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / 'sheet.pdf'
            page = canvas.Canvas(str(pdf), pagesize=(792, 612))
            page.setFont('Helvetica-Bold', 8)
            page.drawString(12, 580, 'Tests / CI (general)')
            page.drawString(593, 580, 'SRSWOR: mean, total')
            page.showPage()
            page.setFont('Helvetica-Bold', 8)
            page.drawString(12, 580, 'Placeholder')
            page.drawString(206, 580, 'Stratified sample size')
            page.drawString(770, 20, '.')
            page.save()
            good = solution('Side 1 / 第 4 栏 / SRSWOR: mean, total', '$c=d$')
            self.assertEqual(inspect(sheet, good, sheet_pdf=pdf)[0], [])
            good = solution('Side 2 / 第 2 栏 / Stratified sample size', '$e=f$')
            self.assertEqual(inspect(sheet, good, sheet_pdf=pdf)[0], [])
            for label in ['Side 2 / 第 4 栏 / SRSWOR: mean, total', 'Side 1 / 第 3 栏 / SRSWOR: mean, total']:
                errors, _ = inspect(sheet, solution(label, '$c=d$'), sheet_pdf=pdf)
                self.assertTrue(any('printed on Side 1, column 4' in e for e in errors), label)


if __name__ == '__main__':
    unittest.main()

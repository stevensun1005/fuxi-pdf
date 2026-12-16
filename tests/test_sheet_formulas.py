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
        self.assertEqual(totals['steps'], 6)  # Q1 two steps, Q2 one, Q3 three

    def test_spacing_fraction_style_and_highlight_wrappers_are_ignored(self):
        self.assertEqual(norm(r'\HL{\B{$\se(\h\mu)=\h\sigma\sqrt{\tfrac{1-f}{n}}$}}'),
                         norm(r'$\se(\h\mu) = \h\sigma\,\sqrt{\dfrac{1-f}{n}}$'))
        errors, _ = inspect(SHEET, solution('Side 1 / 第 1 栏 / SRSWOR: mean, total',
                                            r'$\se(\h\mu) = \h\sigma\sqrt{\dfrac{1-f}{n}}$'))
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

    def test_table_lookup_in_formula_box_fails_with_a_hint(self):
        where = 'Side 1 / 第 1 栏 / Tests / CI (general)'
        for formula in [r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$，$1-\alpha=0.95\Rightarrow c=1.960$',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$（查表：95\% 那一列 c=1.960）',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$ (c = 1.960)',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$，$c$ = $1.960$',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$，由 t 表得 c = 2',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$，qt(.975, 8)',
                        r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$，ｃ＝２']:
            errors, _ = inspect(SHEET, solution(where, formula))
            self.assertTrue(errors and all(r'\vals' in e for e in errors), (formula, errors))
        # the sheet's own decimals and implications are still verbatim
        errors, _ = inspect(SHEET, solution(where, r'CI: $\h\theta\pm c\cdot \h{\SD}(\tl\theta)$;\ \ $p<0.05\Rightarrow$ reject $H_0$'))
        self.assertEqual(errors, [])

    def test_sheet_text_with_numbers_may_be_joined_and_spaced(self):
        sheet = (r'\begin{document}\hd{Stratified sample size} Proportional: $n\ge c^2\sum W_h\sigma_h^2/\ell^2$\\'
                 r'Strata (7.4): small $\sigma_h$, separated $\mu_h$')
        where = 'Side 2 / 第 2 栏 / Stratified sample size'
        first, second = r'Proportional: $n\ge c^2\sum W_h\sigma_h^2/\ell^2$', r'Strata (7.4): small $\sigma_h$'
        for joiner in [r';\quad ', '；', r'\par ', r'\newline ', r'\par\vspace{0.5ex}', r'\hspace{1.5em}']:
            self.assertEqual(inspect(sheet, solution(where, first + joiner + second))[0], [], joiner)

    def test_by_question_type_blocks_are_named_by_code(self):
        bytype = (ROOT / 'assets/latex/formula-sheet-bytype.tex').read_text(encoding='utf-8')
        formula = r'$\se(\h\mu)=\h\sigma\sqrt{\tfrac{1-f}{n}}$'
        for label in ['第 1 面 / S1. SRSWOR: CI', '第 1 面 / S1', 'Side 1 / 第 1 栏 / S1. SRSWOR: CI for',
                      'Side 1 / column 1 / S1']:
            self.assertEqual(inspect(bytype, solution(label, formula))[0], [], label)
        errors, _ = inspect(bytype, solution('第 1 面 / INFERENCE', formula))  # a section bar has no code
        self.assertTrue(any('gives no column' in e for e in errors), errors)
        errors, _ = inspect(bytype, solution('第 1 面 / 最后一栏横线下方', r'$\sum_{i\ne j}a_ia_j=(\sum a_i)^2-\sum a_i^2$'))
        self.assertTrue(any('X2 下方横线后' in e for e in errors), errors)
        self.assertEqual(inspect(bytype, solution('第 1 面 / X1 下方横线后', r'$\sum_{i\ne j}a_ia_j=(\sum a_i)^2-\sum a_i^2$'))[0], [])

    def test_two_sheets_cited_in_one_step(self):
        bytype = (ROOT / 'assets/latex/formula-sheet-bytype.tex').read_text(encoding='utf-8')
        more = [('bytype.tex', bytype, None)]
        def step(formula, second):
            return [('s.tex', r'\begin{document}' + '\n' +
                     rf'\fstep{{Side 1 / 第 1 栏 / SRSWOR: mean, total}}{{{formula}}}{{{second}}}' + '\n' + r'\vals{x}')]
        ok = r'$\se(\h\mu)=\h\sigma\sqrt{\tfrac{1-f}{n}}$'
        self.assertEqual(inspect(SHEET, step(ok, '第 1 面 / S1. SRSWOR: CI'), more_sheets=more)[0], [])
        # printed on the by-topic sheet only, so also citing the by-question-type sheet is wrong
        topic_only = r'$p<0.05\Rightarrow$ reject $H_0$'
        errors, _ = inspect(SHEET, [('s.tex', r'\begin{document}\fstep{Side 1 / 第 1 栏 / Tests / CI (general)}'
                                             rf'{{{topic_only}}}{{第 1 面 / I1}}')], more_sheets=more)
        self.assertTrue(errors and all('(bytype.tex)' in e for e in errors), errors)
        # ... so say so in the third argument; leaving it out is an error once a second sheet is given
        two_args = (r'\begin{document}\fstep{Side 1 / 第 1 栏 / Tests / CI (general)}' + rf'{{{topic_only}}}')
        self.assertTrue(any('no location on bytype.tex' in e for e in inspect(SHEET, [('s.tex', two_args)],
                                                                             more_sheets=more)[0]))
        self.assertEqual(inspect(SHEET, [('s.tex', two_args)])[0], [])
        self.assertEqual(inspect(SHEET, [('s.tex', two_args + '{题型版没有}')], more_sheets=more)[0], [])
        # wrapper and fraction-style differences between the two sheets are ignored
        on_both = r'$\Var(\tl\mu)=\R{(1-f)}\dfrac{\sigma^2}{n}$'
        self.assertEqual(inspect(SHEET, step(on_both, '第 1 面 / S1'), more_sheets=more)[0], [])
        # a heading the second sheet lacks
        errors, _ = inspect(SHEET, step(ok, '第 1 面 / Q9. Nothing'), more_sheets=more)
        self.assertTrue(any('names no sheet heading' in e for e in errors), errors)
        # like LaTeX's optional argument, the third group may follow after one line break, not a blank line
        text = r'\begin{document}' + '\n' + r'\fstep{Side 1 / 第 1 栏 / SRSWOR: mean, total}{' + ok + '}'
        self.assertTrue(inspect(SHEET, [('s.tex', text + '\n{第 9 面 / Q9}')], more_sheets=more)[0])
        self.assertTrue(inspect(SHEET, [('s.tex', text + '%\n{第 9 面 / Q9}')], more_sheets=more)[0])
        self.assertEqual(inspect(SHEET, [('s.tex', text + '\n\n{第 9 面 / Q9}')])[0], [])
        # each location is checked only against its own sheet: a by-topic label cannot be satisfied by
        # the by-question-type sheet, nor the other way round
        errors, _ = inspect(SHEET, [('s.tex', r'\begin{document}\fstep{Side 1 / 第 1 栏 / S1}{' + ok + '}{第 1 面 / S1}')],
                            more_sheets=more)
        self.assertTrue(any('names no sheet heading' in e for e in errors), errors)
        errors, _ = inspect(SHEET, step(ok, 'Side 1 / 第 1 栏 / SRSWOR: mean, total'), more_sheets=more)
        self.assertTrue(any('names no sheet heading of bytype.tex' in e for e in errors), errors)

    def test_codes_only_name_blocks(self):
        bytype = (ROOT / 'assets/latex/formula-sheet-bytype.tex').read_text(encoding='utf-8')
        tail = r'$\sum_{i\ne j}a_ia_j=(\sum a_i)^2-\sum a_i^2$'
        for label in ['第 1 面 / S1，SRSWOR', '第 1 面 / S1、S2', '第 1 面 / X1下方横线后', '第 1 面 / x1 下方横线后']:
            formula = tail if 'X1' in label.upper() else r'$f=\tfrac nN$'
            self.assertEqual(inspect(bytype, solution(label, formula))[0], [], label)
        # a by-topic heading that merely starts with a code-like token is matched by its words, and needs a column
        from reportlab.pdfgen import canvas
        sheet = r'\begin{document}\hd{T2 test for two means} $a=b$ \hd{T2 statistic, Hotelling} $c=d$'
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / 'sheet.pdf'
            page = canvas.Canvas(str(pdf), pagesize=(792, 612))
            page.setFont('Helvetica-Bold', 8)
            page.drawString(12, 580, 'T2 test for two means')
            page.showPage()
            page.setFont('Helvetica-Bold', 8)
            page.drawString(403, 580, 'T2 statistic, Hotelling')
            page.drawString(770, 20, '.')
            page.save()
            errors, _ = inspect(sheet, solution('Side 1 / 第 1 栏 / T2 statistic, Hotelling', '$c=d$'), sheet_pdf=pdf)
            self.assertTrue(any("'T2 statistic, Hotelling' is printed on Side 2" in e for e in errors), errors)
        errors, _ = inspect(sheet, solution('第 1 面 / T2 test for two means', '$a=b$'))
        self.assertTrue(any('gives no column' in e for e in errors), errors)

    def test_notation_that_prints_the_same_is_the_same(self):
        sheet = r'\begin{document}\hd{ANOVA} $F=MS_{\text{Trt}}/MS_{\text{Res}}$\\ $P(R_i=1\mid y_i)$ \hd{Two lines} $a=b$\\ $c=d$'
        for formula in [r'$F=MS_{Trt}/MS_{Res}$', r'$P(R_i=1|y_i)$']:
            self.assertEqual(inspect(sheet, solution('Side 1 / 第 1 栏 / ANOVA', formula))[0], [], formula)
        self.assertEqual(inspect(sheet, solution('Side 1 / 第 1 栏 / Two lines', r'$a=b,\ c=d$'))[0], [])
        self.assertEqual(inspect(sheet, solution('Side 1 / 第 1 栏 / Two lines', r'$a=b\;c=d$'))[0][:1],
                         inspect(sheet, solution('Side 1 / 第 1 栏 / Two lines', r'$a=bc=d$'))[0][:1])

    def test_block_side_is_checked_against_the_printed_sheet(self):
        from reportlab.pdfgen import canvas
        sheet = r'\begin{document}\sd{DESIGN}\blk{D1. Test / CI} $a=b$ \blk{T2. Stratified proportion} $c=d$'
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / 'sheet.pdf'
            page = canvas.Canvas(str(pdf), pagesize=(792, 612))
            page.setFont('Helvetica-Bold', 8)
            page.drawString(12, 580, 'D1. Test / CI')
            page.showPage()
            page.setFont('Helvetica-Bold', 8)
            page.drawString(12, 580, 'DESIGN')
            page.drawString(206, 580, 'T2. Stratified proportion')
            page.drawString(770, 20, '.')
            page.save()
            for label in ['第 2 面 / T2. Stratified proportion', '第 2 面 / T2', 'Side 2 / 第 2 栏 / T2']:
                self.assertEqual(inspect(sheet, solution(label, '$c=d$'), sheet_pdf=pdf)[0], [], label)
            for label in ['第 1 面 / T2', 'Side 2 / 第 3 栏 / T2']:
                errors, _ = inspect(sheet, solution(label, '$c=d$'), sheet_pdf=pdf)
                self.assertTrue(any('printed on Side 2, column 2' in e for e in errors), (label, errors))

    def test_pdf_ligatures_do_not_hide_headings(self):
        from check_sheet_formulas import key
        self.assertEqual(key('Stratiﬁed: CI'), key('Stratified: CI'))
        self.assertEqual(key('Diﬀerence / audit'), key('Difference / audit'))

    def test_rewritten_formula_fails(self):
        errors, _ = inspect(SHEET, solution('Side 1 / 第 1 栏 / SRSWOR: mean, total',
                                            r'$\se(\h\mu)=\h\sigma\sqrt{\tfrac{1}{n}}$'))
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

    def test_plain_highlight_box_has_no_background(self):
        """A formula inside a tinted block must not sit on a white patch in the plain version."""
        sheets = ['assets/latex/formula-sheet.tex', 'assets/latex/formula-sheet-bytype.tex',
                  'examples/formula-sheet/formula-sheet.tex', 'examples/formula-sheet/formula-sheet-bytype.tex']
        for relative in sheets:
            with self.subTest(file=relative):
                code = '\n'.join(line.split('%', 1)[0] for line in
                                 (ROOT / relative).read_text(encoding='utf-8').splitlines())
                plain = code[code.index(r'\ifdefined\HLON'):code.index(r'\fi', code.index(r'\ifdefined\HLON'))]
                plain = plain[plain.index(r'\else'):]
                self.assertIn(r'\setlength{\fboxrule}{0pt}\fbox{#1}', plain)
                self.assertNotIn(r'\colorbox', plain)
        for path in list((ROOT / 'assets').rglob('*.tex')) + list((ROOT / 'examples').rglob('*.tex')):
            with self.subTest(file=path.name):
                code = '\n'.join(line.split('%', 1)[0] for line in path.read_text(encoding='utf-8').splitlines())
                self.assertNotIn(r'\colorbox{white}', code)


if __name__ == '__main__':
    unittest.main()

"""Real math everywhere: scripts/check_inline_math.py, and the name macros every template shares.

Needs no TeX: the checker reads LaTeX sources only.
"""
from pathlib import Path
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/check_inline_math.py'
spec = importlib.util.spec_from_file_location('check_inline_math', SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


def doc(body, preamble=''):
    return '\\documentclass{article}\n' + preamble + '\\begin{document}\n' + body + '\n\\end{document}\n'


def rules(body, **extra):
    return [rule for _line, _col, rule, _snippet, _why in checker.check_text(doc(body), extra or None)]


class FlaggedPatterns(unittest.TestCase):
    CASES = {
        'ascii-operator': ['if x <= y then', 'a -> b', 'A => B', 'a != b', 'x == y', 'x >= 0', '$x$ <= $y$'],
        'ascii-equation': ['A = MTTF / (MTTF + MTTR)', 'so x=1 here', '$C$ = cofactors', 'rows = edges'],
        'ascii-compare': ['reject when p < 0.05 holds', 'p < .05', 'if a<b then', 'a \\textless{} b'],
        'script': ['x^2 grows', 'n\\^{}2 grows', 'x_{ij}', 'a_i and b', 'block a\\_i of disk i', 'x\\_\\{ij\\} entries',
                   'D\\_1 xor D\\_2', 'x\\textsuperscript{2}', 'a\\textsubscript{i}', 'block a\\_\\allowbreak{}i here'],
        'times': ['Invertibility, 2x2 inverse', 'a 3 x 3 matrix'],
        'function': ['sum\\_i x', 'log\\_2 n', 'max\\_{i} x', 'sqrt(n) steps', 'about log2 n levels', 'log(n) depth', 'ln(2) is',
                     'sum\\_\\allowbreak{}i x', 'sorting costs n log n', 'depth lg n'],
        'big-o': ['runs in O(n log n) time', 'O(1) lookup', 'Theta(n^2) pairs', 'Θ(n) work', 'O (n) scan', 'o(n) extra'],
        'probability': ['P(A|B) is', 'Pr(X|Y)', 'E[X] is', 'Var(X) is', 'Pr[A] is'],
        'unicode': ['x ≤ y', 'a ≠ b', '≈ 0.99977', '3×3 matrix', 'α is', 'x ∈ S', 'p² is', '∑ over i', '√2',
                    '3 \\texttimes{} 3', '\\textpm 5', 'a \N{MINUS SIGN} b', 'a ≪ b', 'f ∘ g', 'x＝y', 'x＜y'],
    }

    def test_each_pattern_is_flagged(self):
        for rule, samples in self.CASES.items():
            for sample in samples:
                with self.subTest(rule=rule, sample=sample):
                    self.assertIn(rule, rules(sample))

    def test_text_inside_math_is_checked(self):
        self.assertIn('unicode', rules(r'$a \text{ for all ≤ } b$'))
        self.assertIn('ascii-operator', rules(r'\begin{align*} a &= b && \text{if x <= y} \end{align*}'))

    def test_reports_line_and_snippet(self):
        found = checker.check_text(doc('fine line\nruns in O(n log n) time'))
        self.assertEqual(len(found), 1)
        line, _col, rule, snippet, why = found[0]
        self.assertEqual((line, rule), (4, 'big-o'))
        self.assertIn('O(n log n)', snippet)
        self.assertIn('$O(n\\log n)$', why)


class Exclusions(unittest.TestCase):
    CLEAN = [
        r'runs in $O(n\log n)$ time; $\sum_i x_i$; $x\le y$; $\Pr(A\mid B)$; $\log_2 n$',
        r'\[ x^2 \le y \]', r'\( a_i \)', r'$$ a <= b $$',
        r'\begin{equation*} x_{ij} = 1 \end{equation*}', r'\begin{align} a &\to b \end{align}',
        r'\begin{gather*} \alpha \end{gather*}', r'\begin{multline*} p^2 \end{multline*}',
        r'\ensuremath{x^2}',
        r'$a \text{ for all $i\le n$} b$',                       # math inside \text inside math is math
        r'\texttt{if (a <= b \&\& c != d) x_1 = y^2;}',          # code
        r'\verb|x_i <= y^2|', r'\lstinline|a->b|',
        '\\begin{verbatim}\nx_i <= y^2  ≤  O(n log n)\n\\end{verbatim}',
        '\\begin{lstlisting}\nfor i in range(n): s += x[i]**2  # O(n)\n\\end{lstlisting}',
        r'\url{https://example.org/a_b?x=1&y=2}', r'\href{https://example.org/x_y?q=1}{the page}',
        r'max\_len and buffer\_size',                          # escaped underscore: identifiers
        r'\label{eq:a_b} \ref{sec:x_y} \includegraphics[width=3cm]{fig_1.png}',
        '% x <= y and O(n log n) in a comment\nplain text',
        r'one row per edge · arrows → and ← as separators',
        r'\begin{tikzpicture}\draw[->] (0,0) -- (1,1);\end{tikzpicture}',
        r'\begin{tabular}{>{\raggedright}p{2cm}<{}l} a & b \end{tabular}',
        r'\begin{tcolorbox}[colback=gray!4,title={Box}] text \end{tcolorbox}',
        r'C\# and 50\% and \$5 and A \& B',
        r'register 0x1F and version 2.0x',
        r'MIT 6.033 · Spring 2018 · Lecture 14 · CC BY-NC-SA 4.0',
        r'p\_value and write\_\allowbreak{}back', r'1\textsuperscript{st} place', r'5 \textmu m',
        r'\begin{tabular}{>{$}c<{$}l} x^2 & text \\ a_i & more \end{tabular}',  # math columns
        r'\begin{tabular}{>{$\displaystyle}r<{$}} \frac{a}{b} = c \end{tabular}',
        r'\tcbox[colback=red]{x} \newgeometry{left=1cm} \adjustbox{width=3cm}{x} \foo[col sep=comma]{data.csv}',
    ]

    def test_clean_text_passes(self):
        for body in self.CLEAN:
            with self.subTest(body=body):
                self.assertEqual(checker.check_text(doc(body)), [])

    def test_percent_inside_verbatim_and_urls_is_not_a_comment(self):
        for lead in [r'\verb|50%|', r'\url{https://ex.org/a%20b}', r'\href{https://ex.org/a%20b}{x}',
                     r'\lstinline|printf("%d", x)|', '\\begin{verbatim}\n100%\n\\end{verbatim}']:
            with self.subTest(lead=lead):
                self.assertEqual(rules(lead + '\nruns in O(n log n) time\nand x <= y'), ['big-o', 'ascii-operator'])

    def test_text_column_of_a_math_table_is_still_checked(self):
        self.assertIn('ascii-operator', rules(r'\begin{tabular}{>{$}c<{$}l} x^2 & if a <= b \end{tabular}'))

    def test_title_of_a_declared_math_box_is_text(self):
        body = '\\begin{board}[板书：P = D1 ⊕ D2]\nP &= D_1\\oplus D_2\n\\end{board}'
        self.assertEqual(set(rules(body, **{'math-env': ['board']})), {'ascii-equation', 'unicode'})
        clean = '\\begin{board}[板书：$P=D_1\\oplus D_2$]\nP &= D_1 && \\note{代入 $N=4$}\n\\end{board}'
        self.assertEqual(rules(clean, **{'math-env': ['board']}), [])

    def test_generated_escapes_are_read_as_printed(self):
        sys.path.insert(0, str(ROOT / 'examples'))
        import latex_exam
        import latex_walkthrough
        for text in ['sum_i x_i over all disks', 'parity block a_i of disk i', 'x_{ij} entries', 'D_1 xor D_2']:
            with self.subTest(text=text):
                self.assertTrue(rules(latex_exam.tex(text)))
                self.assertTrue(rules(latex_walkthrough.prose(text)))
        self.assertEqual(rules(latex_exam.tex('the `max_len` field and write_back')), [])

    def test_preamble_is_not_checked(self):
        source = doc('clean', preamble='\\newcommand{\\le2}{x <= y}\n\\tikzset{a/.style={inner sep=2pt}}\n')
        self.assertEqual(checker.check_text(source), [])

    def test_file_declares_its_own_environments(self):
        body = '\\begin{board}[t]\nP_i &= D_{1,i}\\oplus D_{2,i} && \\note{x}\n\\end{board}'
        self.assertIn('script', rules(body))
        self.assertEqual(rules(body, **{'math-env': ['board']}), [])
        source = '% check_inline_math: math-env=board code-cmd=inlinecode\n' + doc(body + r' \inlinecode{a<=b}')
        self.assertEqual(checker.check_text(source), [])


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True,
                              text=True, encoding='utf-8')

    def test_exit_codes_and_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            good, bad = Path(tmp, 'good.tex'), Path(tmp, 'bad.tex')
            good.write_text(doc(r'$O(n\log n)$'), encoding='utf-8')
            bad.write_text(doc('O(n log n) and x <= y'), encoding='utf-8')
            ok = self.run_cli(good)
            self.assertEqual(ok.returncode, 0)
            self.assertTrue(ok.stdout.startswith('PASS: '))
            fail = self.run_cli(good, bad)
            self.assertEqual(fail.returncode, 1)
            self.assertRegex(fail.stdout, r'FAIL: .*bad\.tex:3: .*O\(n log n\).* — ')
            as_json = json.loads(self.run_cli(bad, '--json').stdout)
            self.assertEqual({f['rule'] for f in as_json[str(bad)]}, {'big-o', 'ascii-operator'})
            self.assertEqual(self.run_cli(Path(tmp, 'missing.tex')).returncode, 2)


class CommittedSources(unittest.TestCase):
    def test_templates_and_examples_pass(self):
        files = sorted((ROOT / 'assets/latex').glob('*.tex')) + sorted((ROOT / 'examples').rglob('*.tex'))
        self.assertGreater(len(files), 10)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertEqual(checker.check_text(path.read_text(encoding='utf-8')), [])


NAME_START, NAME_END = '%% ── fuxi-pdf 姓名 开始', '%% ── fuxi-pdf 姓名 结束 ──'
NAMED = ['assets/latex/template.tex', 'assets/latex/sheet-solutions.tex', 'assets/latex/formula-sheet.tex',
         'assets/latex/formula-sheet-bytype.tex', 'assets/latex/preamble.tex']


def code(text):
    return re.sub(r'(?<!\\)%.*', '', text)


class CandidateName(unittest.TestCase):
    def test_every_latex_template_defines_the_pair_empty_by_default(self):
        for relative in NAMED + ['assets/latex/mock-exam.tex']:
            with self.subTest(file=relative):
                text = code((ROOT / relative).read_text(encoding='utf-8'))
                self.assertRegex(text, r'\\(?:NewDocumentCommand|newcommand)\{\\candidatename\}')
                self.assertRegex(text, r'\\newcommand\{\\candidateid\}')
                self.assertRegex(text, r'\\candidatename\{\}')
                self.assertRegex(text, r'\\candidateid\{\}')
                # no real name is set in a template: every call that is not a comment stays empty
                self.assertEqual(re.findall(r'\\candidate(?:name|id)(?:\[[^\]]*\])*\{([^{}]+)\}', text), [])

    def test_one_shared_block_printed_on_cover_and_footer(self):
        blocks = []
        for relative in NAMED:
            text = (ROOT / relative).read_text(encoding='utf-8')
            start = text.index(NAME_START)
            blocks.append(text[start:text.index(NAME_END, start)])
        self.assertEqual(len(set(blocks)), 1, 'the name block is copied verbatim into every template')
        for relative in ['assets/latex/template.tex', 'assets/latex/sheet-solutions.tex', 'assets/latex/preamble.tex']:
            with self.subTest(file=relative):
                self.assertRegex(code((ROOT / relative).read_text(encoding='utf-8')), r'\\fancyfoot\[L\]\{[^\n]*\\candidatefoot\}')
        for relative in ['assets/latex/template.tex', 'assets/latex/sheet-solutions.tex']:
            body = code((ROOT / relative).read_text(encoding='utf-8')).split('\\begin{document}')[1]
            self.assertIn('\\withcandidate{', body, relative)

    def test_formula_sheets_keep_the_blank_line_when_no_name_is_set(self):
        for relative in ['assets/latex/formula-sheet.tex', 'assets/latex/formula-sheet-bytype.tex']:
            with self.subTest(file=relative):
                text = code((ROOT / relative).read_text(encoding='utf-8'))
                self.assertIn(r'\newcommand{\namefill}[2]{\ifx#2\empty\else', text)
                self.assertIn(r'Name: \namefill{2in}{\CandidateName}\quad ID\#: \namefill{1.2in}{\CandidateID}', text)

    def test_typst_and_markdown_templates(self):
        typst = (ROOT / 'assets/typst/template.typ').read_text(encoding='utf-8')
        self.assertIn('#let candidate-name = none', typst)
        self.assertIn('#let candidate-id = none', typst)
        self.assertIn('candidate-label', typst.split('#set page(footer:')[1])
        for path in sorted((ROOT / 'assets/markdown').glob('*.md')):
            with self.subTest(file=path.name):
                self.assertRegex(path.read_text(encoding='utf-8'), r'<!-- Prepared for: <姓名> \(<user id>\) -->')


if __name__ == '__main__':
    unittest.main()

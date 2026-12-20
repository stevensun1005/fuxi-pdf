"""A mock-test question paper and its solutions booklet must describe the same test, and the paper must hold no answers."""
from contextlib import redirect_stdout
import io
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / 'examples' / 'formula-sheet'
sys.path.insert(0, str(ROOT / 'scripts'))
import check_mock_exam  # noqa: E402

PAPER = r"""\totalmarks{5}
\begin{document}
\makecover
\question{1}{3}{Mean}
An SRSWOR of $n=100$ from $N=2000$ gives $\bar y=52.0$. % n was 120 in a draft
\subq{a}{1} Find $f$.
\answerspace{2.5cm}
\subq{b}{2} Give a 95\% CI using $\frac12$ of the width.
\answerlines{3}
\question{2}{2}{Choice}
Find the complete solution, then pick one.
\begin{choices}[2]
\choice $1/2$
\choice $2$
\end{choices}
\end{document}
"""
SOLUTIONS = r"""\begin{document}
\qhead{Question 1　均值}{3 marks}
\begin{qbox}
\textbf{1.} An SRSWOR of $n = 100$ from $N=2000$\\[4pt] gives $\bar y=52$. (a) Find $f$. (b) Give a 95\% CI using $\frac{1}{2}$ of the width.
\end{qbox}
\qpart{a}{f}
\begin{board}[板书]\begin{align*}f=100/2000=0.05\end{align*}\end{board}
\qpart{b}{CI}
\begin{board}[板书]\begin{align*}52\pm1.960(0.78)\end{align*}\end{board}
\qhead{Question 2　选择}{2 marks}
\begin{qbox}
\textbf{2.} Find the complete solution, then pick one. (A) $1/2$\quad (B) $2$
\end{qbox}
\begin{eng}(A)\end{eng}
\end{document}
"""


def check(paper, solutions):
    """Run the CLI on two temporary files; return (exit code, output lines)."""
    with tempfile.TemporaryDirectory() as tmp:
        p, s = Path(tmp, 'paper.tex'), Path(tmp, 'solutions.tex')
        p.write_text(paper, encoding='utf-8')
        s.write_text(solutions, encoding='utf-8')
        out = io.StringIO()
        with redirect_stdout(out):
            code = check_mock_exam.main([str(p), str(s)])
    return code, out.getvalue().splitlines()


class MockExamCheckerTests(unittest.TestCase):
    def assertFails(self, paper, solutions, fragment):
        code, lines = check(paper, solutions)
        self.assertEqual(code, 1, lines)
        self.assertTrue(lines and all(line.startswith('FAIL: ') for line in lines), lines)
        self.assertTrue(any(fragment in line for line in lines), (fragment, lines))

    def test_minimal_pair_passes(self):
        # spacing, \frac12 vs \frac{1}{2}, 52.0 vs 52, a \\[4pt] break, a commented-out number,
        # "solution" as an ordinary word and parts solved without \qpart are all fine
        code, lines = check(PAPER, SOLUTIONS)
        self.assertEqual(code, 0, lines)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith('PASS: 2 questions, 5 marks'), lines)
        code, lines = check(PAPER, SOLUTIONS.replace(r'\qpart{a}{f}', '').replace(r'\qpart{b}{CI}', ''))
        self.assertEqual(code, 0, lines)

    def test_marks_mismatch(self):
        self.assertFails(PAPER, SOLUTIONS.replace('{3 marks}', '{4 marks}'), 'paper says 3 marks, solutions say 4')

    def test_total_mismatch(self):
        self.assertFails(PAPER.replace(r'\totalmarks{5}', r'\totalmarks{6}'), SOLUTIONS, 'questions add up to 5')
        self.assertFails(PAPER.replace(r'\totalmarks{5}', ''), SOLUTIONS, r'no \totalmarks')

    def test_missing_or_misnumbered_question(self):
        one = SOLUTIONS[:SOLUTIONS.index(r'\qhead{Question 2')] + r'\end{document}'
        self.assertFails(PAPER, one, 'paper has 2 questions but the solutions have 1')
        self.assertFails(PAPER.replace(r'\question{2}', r'\question{3}'), SOLUTIONS, 'expected 1..2 in order')

    def test_parts_must_add_up(self):
        self.assertFails(PAPER.replace(r'\subq{b}{2}', r'\subq{b}{3}'), SOLUTIONS, 'parts add up to 4 marks')
        self.assertFails(PAPER.replace(r'\subq{a}{1}', r'\subq{a}{}'), SOLUTIONS, 'give all or none')

    def test_extra_qpart_letter(self):
        self.assertFails(PAPER, SOLUTIONS.replace(r'\qpart{b}{CI}', r'\qpart{b}{CI}\qpart{c}{extra}'),
                         r'\qpart c but the paper')
        self.assertFails(PAPER, SOLUTIONS.replace(r'\begin{eng}', r'\qpart{a}{choice}\begin{eng}'),
                         "paper's parts are none")

    def test_answer_leak_in_paper(self):
        end = r'\end{document}'
        for leak in [r'\begin{eng}(A)\end{eng}', r'\fstep{Side 1}{$f=n/N$}', r'\rub{1 mark each}',
                     r'\begin{board}x\end{board}', 'Answer: (A)', '参考答案见下', 'Solution: $f=0.05$']:
            self.assertFails(PAPER.replace(end, leak + '\n' + end), SOLUTIONS, 'answer material')

    def test_changed_number(self):
        self.assertFails(PAPER.replace('n=100', 'n=120'), SOLUTIONS, 'only in paper: 120; only in solutions: 100')
        self.assertFails(PAPER, SOLUTIONS.replace('(B) $2$', '(B) $3$'), 'Question 2: numbers differ')

    def test_prose_units_are_numbers(self):
        # "1 in 6" and "30 cm" are question data, not layout lengths
        paper = PAPER.replace('Find $f$.', 'Find $f$ for 1 in 6 units of 30 cm.')
        sols = SOLUTIONS.replace('Find $f$.', 'Find $f$ for 1 in 6 units of 30 cm.')
        self.assertEqual(check(paper, sols)[0], 0)
        self.assertFails(paper, sols.replace('1 in 6', '2 in 6'), 'only in paper: 1; only in solutions: 2')
        self.assertFails(paper, sols.replace('30 cm', '40 cm'), 'only in paper: 30; only in solutions: 40')

    def test_missing_qpart_letter(self):
        self.assertFails(PAPER, SOLUTIONS.replace(r'\qpart{b}{CI}', ''), 'paper has part b')

    def test_layout_and_sections_are_not_question_numbers(self):
        end = r'\end{document}'
        paper = PAPER.replace(r'\question{2}', r'\papersection{Section B (20 marks)}' + '\n' + r'\question{2}')
        paper = paper.replace('Find $f$.', 'Find $f$.\\\\% was 9\n'
                              r'\begin{minipage}[t]{0.4\linewidth}\begin{multicols}{2}x\end{multicols}\end{minipage}')
        self.assertEqual(check(paper, SOLUTIONS)[0], 0, check(paper, SOLUTIONS)[1])
        self.assertEqual(check(PAPER.replace(end, r'Answer: \underline{\hspace{3cm}}' + '\n' + end), SOLUTIONS)[0], 0)

    def test_more_answer_labels(self):
        end = r'\end{document}'
        for leak in ['answer: (B)', r'\textbf{Answer}: (B)', 'Ans: (B)', '解：选 B', '答：选 B']:
            self.assertFails(PAPER.replace(end, leak + '\n' + end), SOLUTIONS, 'answer material')

    def test_question_wording_is_not_an_answer_label(self):
        end = r'\end{document}'
        for wording in ['Find all real solutions: $x$.', 'Answer every question.', '求解：$x$']:
            paper = PAPER.replace(end, wording + '\n' + end)
            self.assertEqual(check(paper, SOLUTIONS)[0], 0, check(paper, SOLUTIONS)[1])
        for leak in [r'Answer: \underline{$x=\pm 2$}', r'$x^2=4$. Answer: (B)', r'\item Solution: $f$']:
            self.assertFails(PAPER.replace(end, leak + '\n' + end), SOLUTIONS, 'answer material')

    def test_qhead_number_must_lead_the_title(self):
        sols = SOLUTIONS.replace(r'\qhead{Question 1', r'\qhead{[p.2, Q3] Question 1')
        self.assertFails(PAPER, sols, "no 'Question N' number")

    def test_sample_test_without_marks(self):
        # a user's sample test that gives no marks: marks rules are skipped, everything else still checked
        paper = (PAPER.replace(r'\totalmarks{5}', '').replace(r'\question{1}{3}', r'\question{1}{}')
                 .replace(r'\question{2}{2}', r'\question{2}{}').replace(r'\subq{a}{1}', r'\subq{a}{}')
                 .replace(r'\subq{b}{2}', r'\subq{b}{}'))
        sols = (SOLUTIONS.replace('{3 marks}', '{分值未给出}').replace('{2 marks}', '{分值未给出}')
                .replace(r'\qhead{Question 1', r'\qhead{Problem 1').replace('均值}', r'均值 {\small[Sample Test p.2, Q3]}}'))
        code, lines = check(paper, sols)
        self.assertEqual(code, 0, lines)
        self.assertTrue(lines[0].startswith('PASS: 2 questions, no marks given'), lines)
        self.assertFails(paper, sols.replace('n = 100', 'n = 120'), 'only in solutions: 120')
        self.assertFails(paper.replace(r'\question{2}{}', r'\question{2}{2}'), sols, 'not a number')

    def test_cover_settings_are_not_question_numbers(self):
        # school-cover settings carry numbers (course code, date, sections); they never count as question data
        cover = (r'\coursecode{MATH 1806}\examdate{December 18, 2026}\examsections{001, 002}\examid{\blankfield}'
                 r'\candidatename[Chen][Alex]{Alex Chen}\candidateid{a2chen}\examtime{50 minutes}'
                 r'\instructions{\item Answer every question; 6 questions.}')
        paper = PAPER.replace(r'\subq{a}{1}', cover + '\n' + r'\subq{a}{1}')
        self.assertEqual(check(paper, SOLUTIONS)[0], 0, check(paper, SOLUTIONS)[1])

    def test_cover_settings_with_two_optional_arguments_are_skipped_anywhere(self):
        # \candidatename[Last][First]{Full} has two optional arguments; its digits are never question numbers,
        # even when the line stands inside a question
        paper = PAPER.replace(r'\subq{a}{1}', r'\candidatename[Chen2][Alex]{Alex Chen 3}\pointstablelabels{Q1}{P2}{S3}{T4}'
                              + '\n' + r'\subq{a}{1}')
        self.assertEqual(check(paper, SOLUTIONS)[0], 0, check(paper, SOLUTIONS)[1])

    def test_missing_qbox(self):
        sols = SOLUTIONS.replace(r'\begin{qbox}' + '\n' + r'\textbf{2.}', r'\textbf{2.}')
        sols = sols.replace(r'(B) $2$' + '\n' + r'\end{qbox}', r'(B) $2$')
        self.assertFails(PAPER, sols, 'no qbox')


class BundledFilesTests(unittest.TestCase):
    def test_demo_pair_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/check_mock_exam.py'),
             str(DEMO / 'mock-exam.tex'), str(DEMO / 'solutions.tex')],
            capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(result.stdout.startswith('PASS: 6 questions, 32 marks'), result.stdout)

    def test_demo_pdf_is_the_question_paper_only(self):
        reader = PdfReader(DEMO / 'mock-exam.pdf')
        self.assertEqual(len(reader.pages), 7)  # cover, five question pages, one Extra Space page
        self.assertEqual(tuple(float(v) for v in reader.pages[0].mediabox), (0, 0, 612, 792))
        text = '\n'.join(page.extract_text() for page in reader.pages)
        for n in range(1, 7):
            self.assertRegex(text, rf'\[\d+\]\s*{n}\.')  # school-exam heading: [marks] number.
        self.assertIn('Page 7 of 7', text)
        for marker in ['English answer', '原公式', '代入', '评分', '易错', '答案', 'Answer:', 'Solution:']:
            self.assertNotIn(marker, text)

    def test_template_is_consistent_and_matches_the_solutions_template(self):
        template = (ROOT / 'assets/latex/mock-exam.tex').read_text(encoding='utf-8')
        paper = check_mock_exam.parse_paper(template)
        marks = [float(q['marks']) for q in paper['questions']]
        self.assertEqual([q['num'] for q in paper['questions']], ['1', '2', '3'])
        self.assertEqual(paper['totals'], [f'{sum(marks):g}'])
        self.assertEqual(paper['leaks'], [])
        for q in paper['questions']:
            parts = [float(m) for _, m in q['parts'] if m]
            if parts:
                self.assertEqual(sum(parts), float(q['marks']), q['num'])
        # sheet-solutions.tex solves exactly the questions of the paper template
        errors, summary = check_mock_exam.inspect(
            template, (ROOT / 'assets/latex/sheet-solutions.tex').read_text(encoding='utf-8'))
        self.assertEqual(errors, [])
        self.assertEqual(summary['questions'], 3)



TEMPLATE = ROOT / 'assets/latex/mock-exam.tex'


class SchoolLayoutTests(unittest.TestCase):
    """The question paper is laid out like a school exam paper; names use the macros shared by every template."""

    def test_template_has_the_shared_name_macros(self):
        text = TEMPLATE.read_text(encoding='utf-8')
        self.assertIn(r'\NewDocumentCommand{\candidatename}{o o m}', text)
        self.assertIn(r'\newcommand{\candidateid}[1]{\def\ExamUser{#1}}', text)

    def test_answer_space_has_no_lines_and_choices_no_circles(self):
        for relative in (TEMPLATE, DEMO / 'mock-exam.tex'):
            text = relative.read_text(encoding='utf-8')
            with self.subTest(file=relative.name):
                answerlines = text[text.index(r'\newcommand{\answerlines}'):]
                answerlines = answerlines[:answerlines.index('\n')]
                self.assertNotIn('rule', answerlines)
                self.assertNotIn('leaders', answerlines)
                self.assertNotIn('bigcirc', text)
                self.assertIn(r'label=(\Alph*)', text)

    def test_no_crest_or_school_copyright(self):
        for relative in (TEMPLATE, DEMO / 'mock-exam.tex'):
            text = relative.read_text(encoding='utf-8')
            with self.subTest(file=relative.name):
                self.assertNotIn('©', text)
                self.assertNotIn(r'\copyright', text)
                self.assertNotIn(r'\includegraphics', text)


if __name__ == '__main__':
    unittest.main()

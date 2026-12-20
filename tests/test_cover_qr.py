"""Cover QR code: study and practice materials carry one on the first page; exam-room materials never do.

Needs no TeX. The SVG checks need the ``qrcode`` package (requirements-dev.txt). The decode tests run
only when OpenCV (cv2) is installed; CI does not install it, so there the code itself is checked through
the SVG and the template sources, and the PDFs through their text and link annotations.
"""
from pathlib import Path
import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://github.com/stevensun1005/fuxi-pdf'
SHOWN = URL.removeprefix('https://')  # the printed line under the label
START, END = '%% ── fuxi-pdf 二维码 开始', '%% ── fuxi-pdf 二维码 结束 ──'
SVG = ROOT / 'assets/typst/fuxi-pdf-qr.svg'
MAKE_QR = ROOT / 'tools/make_qr.py'
CALL = re.compile(r'\\skillqr(?![A-Za-z])')

WITH_QR = ['assets/latex/template.tex', 'assets/latex/sheet-solutions.tex', 'assets/latex/mock-exam.tex']
DEMO_WITH_QR = ['examples/output/slide-walkthrough.tex', 'examples/formula-sheet/solutions.tex',
                'examples/formula-sheet/mock-exam.tex']
WITHOUT_QR = ['assets/latex/formula-sheet.tex', 'assets/latex/formula-sheet-bytype.tex', 'assets/latex/preamble.tex',
              'examples/formula-sheet/formula-sheet.tex', 'examples/formula-sheet/formula-sheet-bytype.tex',
              'examples/compact-math/cheatsheet.tex', 'examples/output/exam-reference.tex']
# PDF -> label printed next to the code on page 1
PDF_WITH_QR = {'examples/output/slide-walkthrough.pdf': '用 fuxi-pdf 制作',
               'examples/formula-sheet/solutions.pdf': '用 fuxi-pdf 制作'}
# question paper in the school-exam look: a bare code on the cover and in every page header, no label or printed URL
PDF_EXAM_PAPER = ['examples/formula-sheet/mock-exam.pdf']
PDF_WITHOUT_QR = ['examples/output/exam-reference.pdf', 'examples/compact-math/cheatsheet.pdf',
                  'examples/formula-sheet/formula-sheet.pdf', 'examples/formula-sheet/formula-sheet_HL.pdf',
                  'examples/formula-sheet/formula-sheet-bytype.pdf', 'examples/formula-sheet/formula-sheet-bytype_HL.pdf',
                  'examples/input/demo-slides.pdf']


def read(relative):
    return (ROOT / relative).read_text(encoding='utf-8')


def block(text):
    start = text.index(START)
    return text[start:text.index(END, start) + len(END)]


def code(text):
    """LaTeX without comments (an escaped \\% stays)."""
    return re.sub(r'(?<!\\)%.*', '', text)


def page_texts(relative):
    """Text of each page, whitespace removed; U+2010/U+2011 hyphens (e.g. from Consolas) count as '-'."""
    return [''.join((page.extract_text() or '').split()).replace('\u2010', '-').replace('\u2011', '-')
            for page in PdfReader(ROOT / relative).pages]


def link_pages(relative):
    pages = []
    for number, page in enumerate(PdfReader(ROOT / relative).pages, 1):
        for annot in page.get('/Annots') or []:
            if annot.get_object().get('/A', {}).get('/URI') == URL:
                pages.append(number)
    return pages


def load_make_qr():
    spec = importlib.util.spec_from_file_location('make_qr', MAKE_QR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TemplateTests(unittest.TestCase):
    def test_study_templates_share_one_block_on_by_default_and_call_it(self):
        reference = block(read(WITH_QR[0]))
        for relative in WITH_QR + DEMO_WITH_QR:
            with self.subTest(file=relative):
                text = read(relative)
                self.assertEqual(block(text), reference)
                self.assertNotIn(r'\skillqrfalse', code(text))
        definitions = code(reference)
        self.assertIn(r'\usepackage{qrcode}', definitions)
        self.assertRegex(definitions, r'\\newif\\ifskillqr\s*\\skillqrtrue')
        self.assertIn(r'\newcommand{\skillqr}{\ifskillqr', definitions)
        # the printed URL is set in a fixed mono font, so a document's \ttfamily (e.g. Consolas) cannot change its hyphen
        self.assertIn(r'\fontfamily{lmtt}\selectfont', definitions)

    def test_the_code_is_placed_once_on_the_cover(self):
        """Pin each call to its cover construct: placement in the templates has no PDF to check."""
        for relative in WITH_QR + DEMO_WITH_QR:
            with self.subTest(file=relative):
                text = code(read(relative))
                body = text[text.index(r'\begin{document}'):]
                calls = [m.start() for m in CALL.finditer(body)]
                if r'\makecover' in body:  # question paper: school-exam look, bare code on the cover and in every page header
                    start = text.index(r'\newcommand{\makecover}')
                    definition = text[start:text.index(r'\newcommand', start + 1)]
                    self.assertEqual(definition.count(r'\qrcode[height=1.85cm,level=M]{\skillqrurl}'), 1)
                    self.assertIn(r'\ifskillqr', definition)
                    header = text[text.index(r'\fancyhead[R]'):]
                    self.assertIn(r'\qrcode[height=1.0cm,level=L]{\skillqrurl}', header[:600])
                    self.assertEqual(calls, [])
                    self.assertLess(body.index(r'\makecover'), body.index(r'\question'))
                    continue
                self.assertEqual(len(calls), 1, 'one call in the document body')
                if r'\begin{walkpage}' in body:  # walkthrough: first output page
                    first, end = body.index(r'\begin{walkpage}'), body.index(r'\end{walkpage}')
                else:  # book cover / solutions title: the first centre block, before any contents or new page
                    first, end = body.index(r'\begin{center}'), body.index(r'\end{center}')
                    for marker in (r'\newpage', r'\clearpage', r'\tableofcontents'):
                        if marker in body:
                            self.assertLess(end, body.index(marker), marker)
                self.assertTrue(first < calls[0] < end, 'the call is not on the cover / first page')

    def test_exam_room_sources_have_no_qr(self):
        for relative in WITHOUT_QR:
            with self.subTest(file=relative):
                text = read(relative)
                self.assertNotIn('skillqr', text)
                self.assertNotIn(SHOWN, text)

    def test_every_template_points_to_the_skill_repository(self):
        for relative in WITH_QR:
            with self.subTest(file=relative):
                text = code(read(relative))
                self.assertEqual(re.findall(r'\\newcommand\{\\skillqrurl\}\{([^}]*)\}', text), [URL])
                self.assertIn('{' + SHOWN + '}', text)
        typst = read('assets/typst/template.typ')
        self.assertIn('#let skill-qr = true', typst)
        self.assertIn('image("fuxi-pdf-qr.svg"', typst)
        self.assertTrue((ROOT / 'assets/typst' / 'fuxi-pdf-qr.svg').is_file(), 'the SVG sits next to template.typ')
        self.assertEqual(set(re.findall(r'https?://github\.com/[^\s"<>)]*', typst)), {URL})
        for path in sorted((ROOT / 'assets/markdown').glob('*.md')):
            with self.subTest(file=path.name):
                text = path.read_text(encoding='utf-8')
                self.assertIn(f'<{URL}>', text)
                self.assertEqual(set(re.findall(r'https?://github\.com/[^\s"<>)]*', text)), {URL})
                lines = text.split('\n')
                self.assertLess(next(n for n, line in enumerate(lines) if f'<{URL}>' in line), lines.index('---'),
                                'the line belongs in the header block, before the first ---')

    def test_typst_cover_call_matches_the_preamble(self):
        signature = re.search(r'#let cover\((\w+),', read('assets/typst/preamble.typ'))
        self.assertIsNotNone(signature, 'cover() takes the subject positionally')
        self.assertNotIn(signature.group(1) + ':', re.search(r'#cover\((.*?)\n\)', read('assets/typst/template.typ'),
                                                             re.S).group(1))

    def test_typst_svg_encodes_the_repository(self):
        import qrcode
        from qrcode.constants import ERROR_CORRECT_M

        root = ET.parse(SVG).getroot()
        self.assertEqual(root.tag, '{http://www.w3.org/2000/svg}svg')
        self.assertEqual((root.get('width'), root.get('height')), ('20mm', '20mm'))
        size = int(root.get('viewBox').split()[2])
        qr = qrcode.QRCode(error_correction=ERROR_CORRECT_M, border=0, mask_pattern=load_make_qr().MASK)
        qr.add_data(URL)
        qr.make(fit=True)
        expected = [[int(cell) for cell in row] for row in qr.get_matrix()]
        self.assertEqual(module_matrix(root, size), expected, 'the SVG does not encode ' + URL)
        self.assertEqual(load_make_qr().build(), SVG.read_text(encoding='utf-8'), 'run python tools/make_qr.py')


def module_matrix(root, size):
    """Dark modules of the SVG's single path (runs of M x y h w v1 h-w z)."""
    dark = [[0] * size for _ in range(size)]
    path = root.find('{http://www.w3.org/2000/svg}path').get('d')
    runs = re.findall(r'M(\d+) (\d+)h(\d+)v1h-\3z', path)
    assert ''.join(f'M{x} {y}h{w}v1h-{w}z' for x, y, w in runs) == path.replace('\n', ''), 'unexpected path shape'
    for x, y, w in runs:
        for k in range(int(w)):
            dark[int(y)][int(x) + k] = 1
    return dark


class DemoPdfTests(unittest.TestCase):
    def test_qr_label_and_url_only_on_the_first_page(self):
        for relative, label in PDF_WITH_QR.items():
            with self.subTest(file=relative):
                texts = page_texts(relative)
                self.assertIn(SHOWN, texts[0])
                self.assertIn(''.join(label.split()), texts[0])
                self.assertEqual([n for n, text in enumerate(texts[1:], 2) if SHOWN in text], [])

    def test_printed_url_copies_exactly(self):
        """No normalisation here: a U+2010 hyphen would copy as a wrong address."""
        for relative in PDF_WITH_QR:
            with self.subTest(file=relative):
                self.assertIn(SHOWN, ''.join((PdfReader(ROOT / relative).pages[0].extract_text() or '').split()))

    def test_exam_room_pdfs_have_no_qr_text_or_link(self):
        for relative in PDF_WITHOUT_QR:
            with self.subTest(file=relative):
                self.assertEqual([n for n, text in enumerate(page_texts(relative), 1) if SHOWN in text], [])
                self.assertEqual(link_pages(relative), [])

    def test_link_annotation_only_on_the_first_page(self):
        for relative in PDF_WITH_QR:
            with self.subTest(file=relative):
                pages = link_pages(relative)
                self.assertTrue(pages)
                self.assertEqual(set(pages), {1})


@unittest.skipUnless(importlib.util.find_spec('cv2'), 'OpenCV (cv2) not installed')
class DecodeTests(unittest.TestCase):
    """Decode the rendered code at 300 dpi and at about its printed size (150 dpi)."""

    @staticmethod
    def decode(page, dpi):
        import cv2
        import numpy as np
        image = np.array(page.render(scale=dpi / 72, grayscale=True).to_pil().convert('L'))
        return cv2.QRCodeDetector().detectAndDecode(image)[0]

    def test_first_page_decodes_to_the_repository(self):
        import pypdfium2 as pdfium
        for relative in PDF_WITH_QR:
            document = pdfium.PdfDocument(str(ROOT / relative))
            try:
                for dpi in (300, 150):
                    with self.subTest(file=relative, dpi=dpi):
                        self.assertEqual(self.decode(document[0], dpi), URL)
                for index in range(1, len(document)):
                    with self.subTest(file=relative, page=index + 1):
                        self.assertNotEqual(self.decode(document[index], 150), URL)
            finally:
                document.close()

    def test_question_paper_decodes_on_the_cover_and_every_page(self):
        import pypdfium2 as pdfium
        for relative in PDF_EXAM_PAPER:
            document = pdfium.PdfDocument(str(ROOT / relative))
            try:
                with self.subTest(file=relative, page=1):
                    self.assertEqual(self.decode(document[0], 300), URL)
                for index in range(1, len(document)):
                    page = document[index]
                    import cv2
                    import numpy as np
                    image = page.render(scale=600 / 72, grayscale=True).to_pil().convert('L')
                    w, h = image.size
                    corner = np.array(image.crop((int(w * .8), 0, w, int(h * .1))))
                    corner = np.pad(corner, 80, constant_values=255)
                    with self.subTest(file=relative, page=index + 1):
                        self.assertEqual(cv2.QRCodeDetector().detectAndDecode(corner)[0], URL)
            finally:
                document.close()

    def test_exam_room_pdfs_do_not_decode_to_the_repository(self):
        import pypdfium2 as pdfium
        for relative in PDF_WITHOUT_QR:
            document = pdfium.PdfDocument(str(ROOT / relative))
            try:
                for index in range(len(document)):
                    with self.subTest(file=relative, page=index + 1):
                        self.assertNotEqual(self.decode(document[index], 150), URL)
            finally:
                document.close()

    def test_svg_modules_decode(self):
        import cv2
        import numpy as np
        root = ET.parse(SVG).getroot()
        size = int(root.get('viewBox').split()[2])
        modules = np.array(module_matrix(root, size), dtype=np.uint8)
        for scale in (6, 12):  # about 150 and 300 dpi for a 2 cm code
            image = np.kron(1 - modules, np.ones((scale, scale), dtype=np.uint8)) * 255
            image = np.pad(image, 4 * scale, constant_values=255)
            with self.subTest(scale=scale):
                self.assertEqual(cv2.QRCodeDetector().detectAndDecode(image)[0], URL)


if __name__ == '__main__':
    unittest.main()

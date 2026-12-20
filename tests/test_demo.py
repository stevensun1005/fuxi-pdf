"""Check the actual published PDFs; visual review remains a separate gate."""
from pathlib import Path
import csv
import json
import re
import unicodedata
import unittest

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
REPORT = json.loads((ROOT/'examples/build-report.json').read_text(encoding='utf-8'))
WALK = ROOT/'examples/output/slide-walkthrough.pdf'
EXAM = ROOT/'examples/output/exam-reference.pdf'


def compact(text):
    """NFKC (math italic P -> P, full-width -> ASCII), no backticks, no whitespace."""
    return ''.join(unicodedata.normalize('NFKC', text).replace('`', '').split())


def unescape(text):
    return re.sub(r'\\([%&#_$])', r'\1', text)


def math_tokens(latex):
    """Numbers, words and CJK runs a reader must find on the page for one LaTeX formula.

    Layout (fractions, sub/superscripts, alignment) changes the order of the extracted
    glyphs, so each token is checked on its own; operators and single letters are skipped.
    """
    value = re.sub(r'\\[,;: !]|\\quad', '', latex).replace('{,}', ',')  # 43\,200 -> 43200; 43{,}200 -> 43,200
    value = re.sub(r'\\(?:text|mathrm|mathtt|mathit|textbf|operatorname)\{([^{}]*)\}', r' \1 ', value)
    value = re.sub(r'\\[A-Za-z]+', ' ', value)                     # \frac, \oplus, \bmod ...
    value = unescape(value)
    return re.findall(r'\d[\d.,]*\d|\d|[A-Za-z]{2,}|[\u3400-\u9fff]+', value)


def expected_strings(text):
    """Prose parts of a note or cell verbatim; its $...$ math as tokens."""
    out = []
    for index, part in enumerate(re.split(r'\$([^$]*)\$', text)):
        if index % 2:
            out.extend(math_tokens(part))
        elif part.strip():
            out.extend(line for line in unescape(part).split('\n') if line.strip())
    return out


def block_strings(block, cells_are_latex=False):
    kind = block['type']
    if kind == 'code':
        return [line for line in block['text'].split('\n') if line.strip()]
    if kind == 'board':
        out = expected_strings(block.get('title', '板书'))
        for formula, note in block['lines']:
            out.extend(math_tokens(formula))
            out.extend(expected_strings(note))
        return out
    if kind == 'table':
        cells = [value for row in [block['headers'], *block['rows']] for value in row]
        return [s for value in cells for s in expected_strings(str(value))]
    if kind == 'para':
        return expected_strings(block['text'])
    raise ValueError(kind)


def plain_title(title):
    """A title as it reads in bookmarks and the coverage ledger: inline math without the $ signs."""
    return title.replace('$', '')


def page_numbers_of(location):
    return {key: int(page) for key, page in re.findall(r'\b(C\d\d|A\d|IDX|APP) / p\.(\d+)', location)}


class DemoTests(unittest.TestCase):
    def test_page_counts_and_paper(self):
        self.assertEqual(REPORT['walkthrough_pages'], 15)
        self.assertGreater(REPORT['exam']['pages'], 1)
        for relative, count, dimensions in [
            ('input/demo-slides.pdf', 15, None),
            ('output/slide-walkthrough.pdf', 15, (595.28, None)),
            ('output/exam-reference.pdf', REPORT['exam']['pages'], (612, 792)),
        ]:
            with self.subTest(file=relative):
                reader = PdfReader(ROOT/'examples'/relative)
                self.assertEqual(len(reader.pages), count)
                if dimensions is None:
                    continue
                for page in reader.pages:
                    self.assertAlmostEqual(float(page.mediabox.width), dimensions[0], places=1)
                    if dimensions[1] is None:
                        self.assertGreaterEqual(float(page.mediabox.height), 841.88)
                    else:
                        self.assertAlmostEqual(float(page.mediabox.height), dimensions[1], places=1)
        heights = [round(float(page.mediabox.height), 2) for page in PdfReader(WALK).pages]
        self.assertEqual(heights, REPORT['walkthrough_heights'])

    def test_walkthrough_blocks_preserve_the_complete_teaching_text(self):
        items = json.loads((ROOT/'examples/demo-content.json').read_text(encoding='utf-8'))
        reader = PdfReader(WALK)
        self.assertEqual(len(items), len(reader.pages))
        boards = 0
        for number, (item, page) in enumerate(zip(items, reader.pages), 1):
            actual = compact(page.extract_text())
            expected = [plain_title(item['title']), *expected_strings(item['takeaway'])]
            for section in item['walkthrough']:
                expected.extend(expected_strings(section[1]))
            for block in item['walkthrough_insertions']:
                boards += block['type'] == 'board'
                expected.extend(block_strings(block))
            self.assertEqual([t for t in expected if compact(t) not in actual], [], f'walkthrough p.{number}')
            if any(block['type'] == 'code' for block in item['walkthrough_insertions']):
                fonts = [str(font.get_object().get('/BaseFont', '')) for font in page['/Resources']['/Font'].values()]
                self.assertTrue(any(any(name in font for name in ['Consolas', 'DejaVuSansMono', 'Courier', 'LMMono'])
                                    for font in fonts), fonts)
        self.assertGreaterEqual(boards, 15)

    def test_board_math_is_typeset_not_raw_latex(self):
        text = '\n'.join(page.extract_text() for page in PdfReader(WALK).pages)
        for leaked in ['\\frac', '\\oplus', '\\text{', '&=', '\\mathrm']:
            self.assertNotIn(leaked, text)
        normal = compact(text)
        for value in ['C0011E36', 'C0001000', '43200', '43210', '0.99977', '121.6', '12.2', '79.9',
                      '1.24%', '1.25%', '750000', '1010⊕0110⊕0011', '1111', '0110', '1100']:
            self.assertIn(value, normal)

    def test_chinese_and_english_are_extractable(self):
        walk = PdfReader(WALK)
        for i, term in [(6, '可用性'), (8, 'MTBF'), (10, '镜像'), (11, 'XOR'), (12, '校验')]:
            self.assertIn(term, walk.pages[i].extract_text())
        text = '\n'.join(page.extract_text() for page in PdfReader(EXAM).pages)
        for phrase in ['中文理解', '考试英文表述', '易错', '记住', 'CC BY-NC-SA 4.0', '目录', 'Contents',
                       'English index', 'Source map', 'Katrina LaCurts']:
            self.assertIn(phrase, text)
        self.assertIn('two missing blocks', text.lower())
        labels = [f'C0{c}-Q{q}.' for c in range(1, 8) for q in (1, 2)]
        positions = [text.find(label) for label in labels]
        self.assertNotIn(-1, positions, labels)
        self.assertEqual(positions, sorted(positions))
        self.assertNotRegex(text, r'[a-z]-\n[a-z]')  # no hyphenated English words
        self.assertFalse(set(text) & set('\ufb00\ufb01\ufb02\ufb03\ufb04'))  # no ligature glyphs

    def test_real_source_identity_and_original_page_mapping(self):
        meta = json.loads((ROOT/'examples/source.json').read_text(encoding='utf-8'))
        self.assertEqual(meta['selected_pages'], list(range(1, 16)))
        source = PdfReader(ROOT/'examples/input/demo-slides.pdf')
        walk = PdfReader(WALK)
        for i, level in [(10, 1), (11, 4), (12, 5)]:
            for reader in [source, walk]:
                text = reader.pages[i].extract_text()
                self.assertIn(f'RAID {level}', text)
                self.assertIn('Katrina LaCurts', text)
                self.assertIn(str(meta['selected_pages'][i]), text)
        self.assertEqual(len(walk.outline), 15)
        items = json.loads((ROOT/'examples/demo-content.json').read_text(encoding='utf-8'))
        for number, (entry, item) in enumerate(zip(walk.outline, items), 1):
            self.assertEqual(walk.get_destination_page_number(entry), number - 1)
            self.assertIn(plain_title(item['title']), entry.title)

    def test_excluded_vendor_image_is_replaced_explicitly(self):
        reader = PdfReader(ROOT/'examples/input/demo-slides.pdf')
        self.assertEqual(len(reader.pages[8].images), 0)
        text = reader.pages[8].extract_text()
        self.assertIn('Public adaptation', text)
        self.assertIn('excluded', text)
        meta = json.loads((ROOT/'examples/source.json').read_text(encoding='utf-8'))
        self.assertEqual(meta['replaced_pages'], [9])
        self.assertEqual(REPORT['replaced_source_pages'], [9])
        self.assertIn('Public adaptation', PdfReader(WALK).pages[8].extract_text())

    def test_rotated_source_page_is_upright_when_embedded(self):
        source = PdfReader(ROOT/'examples/input/demo-slides.pdf')
        self.assertEqual(source.pages[-1].rotation, 90)
        walk = PdfReader(WALK)
        self.assertEqual(walk.pages[-1].rotation, 0)
        self.assertIn('https://ocw.mit.edu/terms', walk.pages[-1].extract_text(orientations=(0,)))

    def test_all_exam_teaching_and_answers_survive_pagination(self):
        data = json.loads((ROOT/'examples/exam-content.json').read_text(encoding='utf-8'))
        reader = PdfReader(EXAM)
        actual = compact(''.join(page.extract_text() for page in reader.pages))
        self.assertEqual(len(data['concepts']), 7)
        for item in data['concepts']:
            expected = [item['title']]
            for text in [item['gist'], item['english'], item['takeaway']]:  # prose verbatim, $...$ as math tokens
                expected.extend(expected_strings(text))
            for _, body in item['walkthrough']:
                expected.extend(expected_strings(body))
            expected.extend(s for pair in item['questions'] for value in pair for s in expected_strings(value))
            for block in item['walkthrough_insertions']:
                expected.extend(block_strings(block))
            self.assertEqual([t for t in expected if compact(t) not in actual], [], item['id'])
            self.assertLess(actual.index(compact(expected_strings(item['walkthrough'][0][1].split('\n')[0])[0])),
                            actual.index(compact(expected_strings(item['english'])[0])))
        for appendix in data['appendices']:
            self.assertIn(compact(appendix['title_en']), actual)
            for block in appendix['blocks']:
                if block['type'] in ('table', 'board', 'para', 'code'):
                    missing = [t for t in block_strings(block) if compact(t) not in actual]
                    self.assertEqual(missing, [], appendix['id'])

    def test_printed_concept_destinations_match_actual_pages(self):
        reader = PdfReader(EXAM)
        exam = REPORT['exam']
        self.assertEqual(len(reader.pages), exam['pages'])
        self.assertEqual(set(exam['chapter_pages']), {f'C0{i}' for i in range(1, 8)} | {'IDX', 'APP'})
        self.assertFalse(any(isinstance(entry, list) for entry in reader.outline), 'exam outline must be flat')
        seen = set()
        for destination in reader.outline:
            title = destination.title
            key = title[:3] if title.startswith('C0') else 'IDX' if title.startswith('英文术语') else 'APP'
            seen.add(key)
            self.assertEqual(reader.get_destination_page_number(destination) + 1, exam['chapter_pages'][key], title)
        self.assertEqual(seen, set(exam['chapter_pages']))
        texts = [page.extract_text() for page in reader.pages]
        for key, page in exam['chapter_pages'].items():
            expected = key if key.startswith('C0') else 'English index' if key == 'IDX' else 'Appendices'
            self.assertIn(expected, texts[page - 1], key)
        data = json.loads((ROOT/'examples/exam-content.json').read_text(encoding='utf-8'))
        for appendix in data['appendices']:
            page = exam['appendix_pages'][appendix['id']]
            self.assertIn(appendix['title_en'], texts[page - 1], appendix['id'])
        self.assertIn('Source map', texts[exam['appendix_pages']['A5'] - 1])
        starts = [exam['chapter_pages'][f'C0{i}'] for i in range(1, 8)] + [exam['chapter_pages']['APP'], exam['chapter_pages']['IDX']]
        self.assertEqual(starts, sorted(starts))
        self.assertTrue(all(f'{n} / {exam["pages"]}' in text for n, text in enumerate(texts, 1)))

    def test_ledger_locations_match_the_build_report(self):
        exam = REPORT['exam']
        known = {**exam['chapter_pages'], **exam['appendix_pages']}
        with (ROOT/'examples/coverage.csv').open(encoding='utf-8-sig', newline='') as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual([int(row['page_or_slide']) for row in rows], list(range(1, 16)))
        items = json.loads((ROOT/'examples/demo-content.json').read_text(encoding='utf-8'))
        walk = PdfReader(WALK)
        for row, item in zip(rows, items):
            page = int(row['page_or_slide'])
            self.assertEqual(row['topic'], plain_title(item['title']))
            self.assertIn(compact(plain_title(item['title'])), compact(walk.pages[page - 1].extract_text()))
            self.assertIn(f'slide-walkthrough.pdf p.{page};', row['summary_location'])
            locations = page_numbers_of(row['summary_location'])
            self.assertTrue(locations, row['summary_location'])
            for key, number in locations.items():
                self.assertEqual(number, known[key], (page, key))
            self.assertRegex(row['visual_check'], r'^Reviewed \d{4}-\d{2}-\d{2}: ')
            self.assertIn(REPORT['visual_review'], row['visual_check'])
            self.assertGreater(len(row['visual_check'].split('; ', 1)[-1]), 30)
        self.assertEqual(len({row['visual_check'] for row in rows}), len(rows), 'review notes must be per page')

    def test_availability_example_and_full_inventory(self):
        self.assertAlmostEqual(43200/43210, 0.99976857, places=8)
        text = ''.join(page.extract_text() for page in PdfReader(EXAM).pages)
        self.assertIn('0.99976857', text)
        inventory = json.loads((ROOT/'examples/inventory.json').read_text(encoding='utf-8'))
        self.assertEqual(inventory, {'MIT6.033-L14': 15})

    def test_cjk_fonts_embedded(self):
        """Every font of both outputs, including those inside the embedded slide XObjects."""
        def fonts(resources, seen):
            resources = resources.get_object() if resources else {}
            for reference in resources.get('/Font', {}).values():
                if reference.idnum not in seen:
                    seen.add(reference.idnum)
                    yield reference.get_object()
            for reference in resources.get('/XObject', {}).values():
                xobject = reference.get_object()
                if xobject.get('/Subtype') == '/Form' and reference.idnum not in seen:
                    seen.add(reference.idnum)
                    yield from fonts(xobject.get('/Resources'), seen)

        for path in [WALK, EXAM]:
            names, seen = [], set()
            for page in PdfReader(path).pages:
                for font in fonts(page['/Resources'], seen):
                    name = str(font.get('/BaseFont', font.get('/Name', '')))
                    if font.get('/Subtype') == '/Type3':
                        self.fail(f'{path.name}: Type 3 font {name}')
                    if '/DescendantFonts' in font:  # Type0 (XeLaTeX CID fonts): descriptor sits on the descendant
                        font = font['/DescendantFonts'][0].get_object()
                    descriptor = font['/FontDescriptor'].get_object()
                    self.assertTrue(any(k in descriptor for k in ['/FontFile', '/FontFile2', '/FontFile3']),
                                    f'{path.name}: {name} not embedded')
                    names.append(name)
            self.assertGreater(len(names), 3, path.name)
            self.assertTrue(any('YaHei' in name or 'SimSun' in name or 'CJK' in name for name in names),
                            f'{path.name}: no CJK font found in {names}')
            self.assertTrue(any('Math' in name for name in names), f'{path.name}: no math font in {names}')

if __name__ == '__main__':
    unittest.main()

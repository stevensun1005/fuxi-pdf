"""Regression checks for the published one-page mathematical reference."""
import csv
import ctypes
from fractions import Fraction as F
import json
from pathlib import Path
import re
import unittest

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1] / 'examples' / 'compact-math'
TOPIC = re.compile(r'\\topic\{(\d\d)\}\{([^}]*)\}\{([^}]*)\}')
CITE = re.compile(r'(S\d{2}) p(\d+)(?:[–-](\d+))?')


def printed_citations():
    """(source, page) -> set of section numbers, read from the \\topic source tags."""
    cited = {}
    for section, _title, tag in TOPIC.findall((ROOT / 'cheatsheet.tex').read_text(encoding='utf-8')):
        for sid, first, last in CITE.findall(tag):
            for page in range(int(first), int(last or first) + 1):
                cited.setdefault((sid, page), set()).add(section)
    return cited


class CompactMathTests(unittest.TestCase):
    def test_single_standard_landscape_page(self):
        reader = PdfReader(ROOT / 'cheatsheet.pdf')
        self.assertEqual(len(reader.pages), 1)
        self.assertEqual(tuple(float(v) for v in reader.pages[0].mediabox), (0, 0, 792, 612))
        self.assertEqual(reader.pages[0].get('/Rotate', 0), 0)

    def test_twenty_topics_and_english_survive_export(self):
        text = PdfReader(ROOT / 'cheatsheet.pdf').pages[0].extract_text()
        headings = ['Systems: three pictures', 'Products and transposes', 'Elimination, permutations, LU',
                    'Invertibility', 'Subspaces: the closure test', 'RREF, rank and nullspace',
                    'Consistency and solution count', 'Independence, basis, dimension',
                    'Four fundamental subspaces', 'Matrix spaces and rank one',
                    'Graphs and network matrices', 'Orthogonality and normal equations',
                    'Orthogonal projections', 'Least squares and line fitting', 'Orthonormal columns',
                    'Gram–Schmidt and QR', 'Determinants and elimination',
                    'Cofactors and determinant formulas', 'Inverse, Cramer and volume',
                    'Exam workflow and checks']
        for i, title in enumerate(headings, 1):
            self.assertRegex(text, rf'(?m)^{i:02} .*{re.escape(title)}')
        # Protect English-first density while retaining a few CJK clarifications.
        latin = len(re.findall(r'[A-Za-z]', text))
        chinese = len(re.findall(r'[\u4e00-\u9fff]', text))
        self.assertGreater(chinese, 0)
        self.assertGreater(latin, 10 * chinese)
        self.assertLessEqual(text.count('中文提示'), 6)
        self.assertEqual(text.count('中文提示'), 4)
        self.assertIn('CC BY-NC-SA 4.0', text)
        self.assertIn('MIT OCW · Gilbert Strang · 2011 · Adapted by fuxi-pdf · CC BY-NC-SA 4.0', text)
        self.assertNotIn('\ufffd', text)

    def test_cjk_and_math_fonts_are_embedded(self):
        fonts = PdfReader(ROOT / 'cheatsheet.pdf').pages[0]['/Resources']['/Font']
        names = []
        for ref in fonts.values():
            font = ref.get_object()
            names.append(str(font['/BaseFont']))
            for descendant in font.get('/DescendantFonts', [ref]):
                descriptor = descendant.get_object()['/FontDescriptor'].get_object()
                self.assertTrue(any(k in descriptor for k in ('/FontFile', '/FontFile2', '/FontFile3')))
        self.assertTrue(any('YaHei' in name for name in names))
        self.assertTrue(any('Math' in name for name in names))

    def test_source_inventory_and_citation_bounds(self):
        sources = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))['sources']
        inventory = json.loads((ROOT / 'inventory.json').read_text(encoding='utf-8'))
        self.assertEqual(len(sources), 21)
        self.assertEqual(sum(inventory.values()), 85)
        self.assertEqual(inventory, {s['source_id']: s['pages'] for s in sources})
        with (ROOT / 'coverage.csv').open(encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        actual = [(r['source_id'], int(r['page_or_slide'])) for r in rows]
        expected = {(sid, p) for sid, count in inventory.items() for p in range(1, count + 1)}
        self.assertEqual(len(actual), len(expected))
        self.assertEqual(set(actual), expected)
        manuscript = (ROOT / 'cheatsheet.tex').read_text(encoding='utf-8')
        for sid, first, last in CITE.findall(manuscript):
            self.assertTrue(1 <= int(first) <= int(last or first) <= inventory[sid])

    def test_ledger_matches_printed_citations(self):
        cited = printed_citations()
        self.assertEqual(len(TOPIC.findall((ROOT / 'cheatsheet.tex').read_text(encoding='utf-8'))), 20)
        with (ROOT / 'coverage.csv').open(encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            key = row['source_id'], int(row['page_or_slide'])
            sections = sorted(cited.get(key, ()))
            if sections:
                self.assertEqual(row['disposition'], 'covered', key)
                self.assertEqual(row['summary_location'], 'PDF p1 sections ' + ','.join(sections), key)
                self.assertEqual(row['concept_id'], ';'.join('T' + s for s in sections), key)
            else:
                self.assertNotEqual(row['disposition'], 'covered', key)
                # Attribution pages carry the first section that cites their source.
                first = min(s for (sid, _p), secs in cited.items() if sid == key[0] for s in secs)
                self.assertEqual(row['concept_id'], 'T' + first, key)
        sources = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))['sources']
        for source in sources:
            sections = sorted({s for (sid, _p), secs in cited.items() if sid == source['source_id'] for s in secs})
            self.assertEqual(source['summary_sections'], sections, source['source_id'])
        # Every tag in the source is the one actually printed in the PDF.
        text = re.sub(r'\s+', '', PdfReader(ROOT / 'cheatsheet.pdf').pages[0].extract_text())
        for _section, _title, tag in TOPIC.findall((ROOT / 'cheatsheet.tex').read_text(encoding='utf-8')):
            self.assertIn('[' + re.sub(r'\s+', '', tag) + ']', text)

    def test_worked_examples_are_exact(self):
        # §14 source example: three-point line fit.
        t, b = [F(1), F(2), F(3)], [F(1), F(2), F(2)]
        m, st, stt = len(t), sum(t), sum(x * x for x in t)
        sb, stb = sum(b), sum(x * y for x, y in zip(t, b))
        det = m * stt - st * st
        c, d = (stt * sb - st * stb) / det, (m * stb - st * sb) / det
        self.assertEqual((c, d), (F(2, 3), F(1, 2)))
        e = [y - c - d * x for x, y in zip(t, b)]
        self.assertEqual(e, [F(-1, 6), F(1, 3), F(-1, 6)])
        self.assertEqual(sum(x * x for x in e), F(1, 6))
        self.assertEqual((sum(e), sum(x * y for x, y in zip(t, e))), (0, 0))
        # §13 authored projection.
        a, bb = [F(1), F(2)], [F(3), F(0)]
        k = sum(x * y for x, y in zip(a, bb)) / sum(x * x for x in a)
        p = [k * x for x in a]
        self.assertEqual(p, [F(3, 5), F(6, 5)])
        self.assertEqual(sum(x * (y - z) for x, y, z in zip(a, bb, p)), 0)
        # §03 source LU example and §17 determinant from pivots.
        self.assertEqual([[1 * 2 + 0 * 0, 1 * 1 + 0 * 3], [4 * 2 + 1 * 0, 4 * 1 + 1 * 3]], [[2, 1], [8, 7]])
        self.assertEqual(2 * 7 - 1 * 8, 2 * 3)
        # §04 authored inverse; §19 authored Cramer system and areas.
        self.assertEqual([[2 * 3 + 1 * -5, 2 * -1 + 1 * 2], [5 * 3 + 3 * -5, 5 * -1 + 3 * 2]], [[1, 0], [0, 1]])
        da = 2 * 3 - 1 * 1
        x, y = F(3 * 3 - 1 * 5, da), F(2 * 5 - 3 * 1, da)
        self.assertEqual((x, y), (F(4, 5), F(7, 5)))
        self.assertEqual((2 * x + y, x + 3 * y), (3, 5))
        self.assertEqual((abs(2 * 3 - 0 * 1), F(abs(2 * 3 - 0 * 1), 2)), (6, 3))
        # §16 source Gram–Schmidt example: u2 = a2 - (a1.a2 / a1.a1) a1 = (0,-1,1).
        a1, a2 = [1, 1, 1], [1, 0, 2]
        proj = F(sum(x * y for x, y in zip(a1, a2)), sum(x * x for x in a1))
        self.assertEqual([y - proj * x for x, y in zip(a1, a2)], [0, -1, 1])
        # §18 source example: tridiagonal all-ones determinants follow d_n = d_{n-1} - d_{n-2}.
        def det(rows):
            if len(rows) == 1:
                return rows[0][0]
            return sum((-1) ** j * rows[0][j] * det([r[:j] + r[j + 1:] for r in rows[1:]]) for j in range(len(rows)))
        dn = [det([[1 if abs(i - j) <= 1 else 0 for j in range(n)] for i in range(n)]) for n in range(1, 8)]
        self.assertEqual(dn, [1, 0, -1, -1, 0, 1, 1])
        # §11: a connected graph with v nodes and e edges has e - v + 1 independent loops (Euler).
        v, edges = 4, 5
        self.assertEqual(v - edges + (edges - v + 1), 1)

    def test_no_glyphs_collide_between_lines_and_columns_are_filled(self):
        try:
            import pypdfium2 as pdfium
            import pypdfium2.raw as raw
        except ImportError:  # pragma: no cover
            self.skipTest('pypdfium2 not installed')
        pdf = pdfium.PdfDocument(str(ROOT / 'cheatsheet.pdf'))
        try:
            page = pdf[0]
            width, _height = page.get_size()
            textpage = page.get_textpage()
            ox, oy = ctypes.c_double(), ctypes.c_double()
            boxes = []
            for i in range(textpage.count_chars()):
                if not textpage.get_text_range(i, 1).strip():
                    continue
                left, bottom, right, top = textpage.get_charbox(i)
                if right <= left or top <= bottom:
                    continue
                raw.FPDFText_GetCharOrigin(textpage.raw, i, ctypes.byref(ox), ctypes.byref(oy))
                boxes.append((left, bottom, right, top, oy.value))
        finally:
            pdf.close()
        boxes.sort()
        collisions = []
        for a, (la, ba, ra, ta, ya) in enumerate(boxes):
            for lb, bb, rb, tb, yb in boxes[a + 1:]:
                if lb >= ra:
                    break
                # Glyphs whose baselines are 6 pt or more apart belong to different text lines.
                if abs(ya - yb) >= 6 and min(ta, tb) > max(ba, bb) and min(ra, rb) > max(la, lb):
                    collisions.append((round(la, 1), round(ya, 1), round(yb, 1)))
        self.assertEqual(collisions, [])
        # Four columns between 3.75 mm margins with 7 pt gaps; each ends within 0.2 in of the bottom margin.
        margin = 3.75 / 25.4 * 72
        colw = (width - 2 * margin - 3 * 7) / 4
        for k in range(4):
            x0 = margin + k * (colw + 7)
            lowest = min(b for l, b, r, t, y in boxes if x0 - 1 <= l <= x0 + colw)
            self.assertLess(lowest - margin, 0.2 * 72, f'column {k + 1} leaves a gap at the bottom')


if __name__ == '__main__':
    unittest.main()

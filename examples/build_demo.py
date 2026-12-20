"""Build the fixed real-lecture demo; this is not an automatic course summarizer.

Steps (all XeLaTeX; see latex_walkthrough.py and latex_exam.py):
  1. optional --source-pdf: rebuild examples/input/demo-slides.pdf from the inspected
     15-page OCW lecture PDF, replacing only page 9 with the vector public stand-in card;
  2. examples/output/slide-walkthrough.pdf (+ .tex) from examples/demo-content.json;
  3. examples/output/exam-reference.pdf (+ .tex) from examples/exam-content.json;
  4. previews in docs/assets, inventory.json, coverage.csv and build-report.json.

The per-page review notes in REVIEW record a human visual review of the PDFs this script
produced on REVIEW_DATE. They describe that review, not the current build: after changing
the content or the templates, look at the rebuilt pages again and update REVIEW.
"""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile

import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from latex_walkthrough import build_standin_slide, build_walkthrough  # noqa: E402
from latex_exam import build_exam, read_aux_pages  # noqa: E402

SOURCE = json.loads((ROOT/'examples/source.json').read_text(encoding='utf-8'))
CONTENT = json.loads((ROOT/'examples/demo-content.json').read_text(encoding='utf-8'))
EXAM = json.loads((ROOT/'examples/exam-content.json').read_text(encoding='utf-8'))
PREVIEW_WALKTHROUGH_PAGE = 12

REVIEW_DATE = '2026-12-16'
REVIEW_SCOPE = ('rebuild compared pixel by pixel with the build reviewed on 2026-12-08 (inline math for N, 2N, N+1, A, p and '
                'the block labels) and every changed region inspected at 80-95 dpi; the 2026-12-08 review rendered and '
                'inspected the whole XeLaTeX rebuild (walkthrough page at 60 dpi or more, every exam page at 80-90 dpi)')
REVIEW = {  # page -> what that review checked beyond the common scope
    1: ('walkthrough page also viewed at 200 dpi; replication board (authored numbers) and road-map table checked; '
        'fuxi-pdf QR after the takeaway box (first page only) decodes at 300 and 150 dpi'),
    2: 'prose viewed at 130-150 dpi; red "identify" step and the fault/error/failure and fault-model tables checked (one header wraps a lone "充）", cosmetic)',
    3: 'page-fault board checked: C0011E36 - 00010E36 = C0001000; crash-screen table matches slides 3-5',
    4: 'each screen element (:( face, restart sentence, 25% complete, QR code and stopcode URL, stop code) has its own point; old-vs-new table checked',
    5: 'kernel-panic screen: power symbol, English/French/German/Japanese sentences each explained; exam C01 crash-screen table matches',
    6: 'do nothing / fail-fast / fail-stop / mask and the pink verbs checked against the slide; prose viewed at 130-150 dpi',
    7: 'availability boards recomputed: 43200/43210 = 0.99976857, about 121.6 and 12.2 min/year; outline value .9997 quoted as truncated',
    8: 'section divider: one-line slide, three points (layout, disk failures, dealing with) checked',
    9: ('vector stand-in card shown in place of the excluded vendor image; boards viewed at 130-150 dpi; '
        'AFR 1.24%/1.25%, 125 disks/yr, 2.9 days, 750,000 h, 125 days recomputed'),
    10: 'repeated section divider: fault-model table (single whole-disk failure, location known) checked; title found verbatim in extracted text',
    11: 'RAID 1 board (2N disks, 50%) and read/write claims checked against the slide diagram',
    12: 'all XOR boards recomputed (1111, 0110, 1100); this page is the README preview',
    13: 'RAID 5 parity rotation checked row by row against the slide image, incl. disk-2 recovery and write-conflict boards',
    14: 'summary: pink verbs and the four bold words checked against the slide',
    15: 'rotated licence page embedded upright; OCW terms and licence links checked',
}


def extract_source(full_pdf, output):
    """Public 15-page deck: the original pages, except page 9 (excluded vendor image) -> stand-in card."""
    if sha256(full_pdf.read_bytes()).hexdigest() != SOURCE['upstream_sha256']:
        raise ValueError('Source PDF differs from the inspected version in source.json.')
    reader = PdfReader(full_pdf)
    assert len(reader.pages) == SOURCE['upstream_page_count']
    with tempfile.TemporaryDirectory(prefix='fuxi-src-') as tmp:
        card = PdfReader(build_standin_slide(ROOT, Path(tmp)/'card.pdf')).pages[0]
        writer = PdfWriter()
        for number in SOURCE['selected_pages']:
            writer.add_page(card if number in SOURCE.get('replaced_pages', []) else reader.pages[number-1])
        writer.add_metadata({'/Title': 'MIT 6.033 Lecture 14 - all 15 pages, public adaptation; page 9 replaced',
                             '/Author': SOURCE['author'], '/Subject': SOURCE['resource_url']+' | '+SOURCE['license']})
        with output.open('wb') as handle:
            writer.write(handle)


def build_exam_step(path):
    """Build the exam booklet; also return every recorded page (A1-A5 included) from the .aux."""
    with tempfile.TemporaryDirectory(prefix='fuxi-exam-') as tmp:
        report = build_exam(ROOT, path, Path(tmp))
        report['all_pages'] = read_aux_pages(Path(tmp))
    return report


def exam_preview_page(path, report):
    """First page of C02 that shows a worked board (same rule as latex_exam.py)."""
    texts = [page.extract_text() or '' for page in PdfReader(path).pages]
    first, nxt = report['chapter_pages']['C02'], report['chapter_pages']['C03']
    return next((p for p in range(first, nxt + 1) if '板书' in texts[p-1]), first)


def write_preview(path, name, number):
    doc = pdfium.PdfDocument(str(path))
    image = doc[number-1].render(scale=1.5).to_pil()
    doc.close()
    if name == 'walkthrough':  # long lecture page: preview the slide and the opening points
        gray = image.convert('L')
        bottom = min(image.height, 1650)
        blank = 0
        for y in range(bottom - 1, 900, -1):  # cut inside a blank band, never through a box or a line
            row = gray.crop((0, y, image.width, y + 1))
            blank = blank + 1 if row.getextrema()[0] > 245 else 0
            if blank >= 20:
                bottom = y + 10
                break
        image = image.crop((0, 0, image.width, bottom))
    image.save(ROOT/f'docs/assets/{name}.png')


def write_ledger(walk, walk_report, exam_report, exam_preview):
    source_id = SOURCE['source_id']
    pages = exam_report['all_pages']
    exam_pages = exam_report['pages']
    (ROOT/'examples/inventory.json').write_text(json.dumps({source_id: len(CONTENT)}, indent=2)+'\n',
                                               encoding='utf-8', newline='\n')
    columns = ('source_id lecture_id page_or_slide topic concept_id importance disposition summary_location '
               'explanation_depth visual_check citation notes').split()
    with (ROOT/'examples/coverage.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator='\n')
        writer.writeheader()
        for page, item in enumerate(CONTENT, 1):
            ids = [c['id'] for c in EXAM['concepts'] if page in c['source_pages']] or ['A5']
            locations = '; '.join(key+' / p.'+str(pages[key]) for key in ids)
            points = len(item['slide_points'])
            writer.writerow(dict(
                source_id=source_id, lecture_id='MIT6.033-L14', page_or_slide=page, topic=item['title'].replace('$', ''),
                disposition='administrative' if page == 15 else 'covered', concept_id=item['concept'],
                importance='Full lecture, not an exam prediction',
                summary_location=f'slide-walkthrough.pdf p.{page}; exam-reference.pdf '+locations,
                explanation_depth=f'{points}/{points} slide points lectured (professor-style Chinese, checked by '
                                  'validate_slide_points.py; formulas as LaTeX align* board blocks typeset by XeLaTeX); '
                                  'exam booklet adds English answers',
                visual_check=f'Reviewed {REVIEW_DATE}: {REVIEW_SCOPE}; {REVIEW[page]}',
                citation=f'MIT 6.033 L14 original p.{page}; official outline where identified',
                notes=('Original p.9 vendor image replaced with a labeled vector-only public adaptation card.' if page == 9
                       else 'Original p.15 is the source/license page, retained in the walkthrough and mapped to appendix A5.'
                       if page == 15 else 'Full-lecture page sequence retained.')))
    report = dict(source_pages=len(CONTENT), walkthrough_pages=len(PdfReader(walk).pages),
                  walkthrough_heights=walk_report['heights'],
                  exam=dict(pages=exam_pages, chapter_pages=exam_report['chapter_pages'],
                            appendix_pages={k: v for k, v in pages.items() if k.startswith('A') and k[1:].isdigit()}),
                  replaced_source_pages=SOURCE.get('replaced_pages', []),
                  preview_pages={'walkthrough': PREVIEW_WALKTHROUGH_PAGE, 'exam_reference': exam_preview},
                  visual_review=REVIEW_DATE)
    (ROOT/'examples/build-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n',
                                                   encoding='utf-8', newline='\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--source-pdf', type=Path,
                        help='Rebuild the public adaptation from the inspected original 15-page lecture PDF')
    parser.add_argument('--walkthrough-only', action='store_true',
                        help='Build only the walkthrough and its preview; leave the exam booklet and ledger alone')
    args = parser.parse_args()
    source = ROOT/'examples/input/demo-slides.pdf'
    walk = ROOT/'examples/output/slide-walkthrough.pdf'
    exam = ROOT/'examples/output/exam-reference.pdf'
    for directory in (source.parent, walk.parent, ROOT/'docs/assets'):
        directory.mkdir(parents=True, exist_ok=True)
    if args.source_pdf:
        extract_source(args.source_pdf, source)
    walk_report = build_walkthrough(ROOT, source, walk)
    write_preview(walk, 'walkthrough', PREVIEW_WALKTHROUGH_PAGE)
    if args.walkthrough_only:
        print(json.dumps({'walkthrough': walk_report}, ensure_ascii=False))
        return
    exam_report = build_exam_step(exam)
    preview = exam_preview_page(exam, exam_report)
    write_preview(exam, 'exam-reference', preview)
    print(json.dumps(write_ledger(walk, walk_report, exam_report, preview), ensure_ascii=False))


if __name__ == '__main__':
    main()

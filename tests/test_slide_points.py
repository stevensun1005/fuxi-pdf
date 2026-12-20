"""Point-by-point lecture coverage checks."""
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from validate_slide_points import inspect  # noqa: E402

LONG = '这一点的讲解要说清含义、原因、机制和例子，' * 4


def slide(**overrides):
    base = {
        'original_page': 1,
        'slide_points': [
            {'id': 'p1-1', 'kind': 'bullet', 'text': 'first bullet'},
            {'id': 'p1-2', 'kind': 'figure', 'text': 'diagram'},
            {'id': 'p1-3', 'kind': 'meta', 'text': 'author, page number'},
        ],
        'walkthrough': [
            ['这页在讲什么', '开场。'],
            ['1. 第一点', LONG, ['p1-1']],
            {'heading': '2. 图', 'body': LONG, 'points': ['p1-2']},
            ['收束', '署名见页脚。', ['p1-3']],
        ],
    }
    base.update(overrides)
    return base


class SlidePointTests(unittest.TestCase):
    def test_complete_lecture_passes(self):
        errors, totals = inspect([slide()])
        self.assertEqual(errors, [])
        self.assertEqual((totals['points'], totals['claimed']), (3, 3))

    def test_unlectured_point_fails(self):
        item = slide()
        item['walkthrough'] = item['walkthrough'][:2] + item['walkthrough'][3:]
        errors, _ = inspect([item])
        self.assertTrue(any('not lectured: p1-2' in e for e in errors))

    def test_thin_section_fails_but_meta_is_exempt(self):
        item = slide()
        item['walkthrough'][1] = ['1. 第一点', '只复述一句。', ['p1-1']]
        errors, _ = inspect([item])
        self.assertEqual(len(errors), 1)
        self.assertIn('substantive point', errors[0])

    def test_one_short_section_cannot_cover_many_points(self):
        item = slide()
        item['walkthrough'] = [['合并', LONG, ['p1-1', 'p1-2', 'p1-3']]]
        errors, _ = inspect([item])
        self.assertTrue(any('2 substantive' in e for e in errors))

    def test_overlong_point_fails_even_across_continuation_sections(self):
        item = slide()
        item['walkthrough'].insert(2, ['1（续）', LONG * 10, ['p1-1']])
        errors, _ = inspect([item])
        self.assertTrue(any('p1-1 gets' in e and '<= 700' in e for e in errors))

    def test_long_opening_or_closing_fails(self):
        item = slide()
        item['walkthrough'][0] = ['这页在讲什么', LONG * 6]
        errors, _ = inspect([item])
        self.assertTrue(any('claims no substantive point' in e for e in errors))

    def test_equations_belong_in_board_blocks(self):
        for prose in ['所以 A = 0.9998，', '算一下 700000 ÷ 8760 约 80 年，', '容量是 4/5，']:
            item = slide()
            item['walkthrough'][1] = ['1. 第一点', LONG + prose, ['p1-1']]
            errors, _ = inspect([item])
            self.assertTrue(any('equation in prose' in e for e in errors), prose)
            self.assertEqual(inspect([item], allow_inline_math=True)[0], [])
        item = slide()
        item['walkthrough'][1] = ['1. 第一点', LONG + '变量 `x = 1` 是代码，符号 N 和 MTTR 可以写在正文。', ['p1-1']]
        self.assertEqual(inspect([item])[0], [])

    def test_missing_inventory_unknown_ids_and_bad_kinds_fail(self):
        errors, _ = inspect([slide(slide_points=[])])
        self.assertIn('no slide_points', errors[0])
        item = slide()
        item['walkthrough'].append(['额外', LONG, ['p9-9']])
        item['slide_points'][0]['kind'] = 'bulletin'
        errors, _ = inspect([item])
        self.assertTrue(any('unknown point' in e for e in errors))
        self.assertTrue(any('invalid kind' in e for e in errors))

    def test_inventory_detects_missing_slides(self):
        errors, _ = inspect([slide()], inventory={'deck': 2}, source='deck')
        self.assertIn('Missing page: 2', errors)

    def test_demo_lectures_every_point_on_every_slide(self):
        content = json.loads((ROOT / 'examples/demo-content.json').read_text(encoding='utf-8'))
        inventory = json.loads((ROOT / 'examples/inventory.json').read_text(encoding='utf-8'))
        errors, totals = inspect(content, inventory=inventory, source='MIT6.033-L14')
        self.assertEqual(errors, [])
        self.assertEqual(totals['claimed'], totals['points'])
        self.assertGreaterEqual(totals['points'], 5 * len(content))


if __name__ == '__main__':
    unittest.main()

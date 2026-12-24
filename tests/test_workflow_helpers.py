"""Regression checks for concrete extraction and reporting failure modes."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from script_utils import load_script, slide_issues, selection
from extract_ppt import extract_deck
from lint_speech import check_terms


class WorkflowHelpers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def text(self, name, content):
        p = self.base / name
        p.write_text(content, encoding='utf-8')
        return p

    def cli(self, name, *args):
        return subprocess.run([sys.executable, str(ROOT/'scripts'/name), *map(str, args)],
                              capture_output=True, text=True, encoding='utf-8')

    def test_bilingual_selects_english_and_excludes_metadata(self):
        p = self.text('paired.txt', '[Slide 1] 中文\n中文稿\n[Slide 1] Cover\nEnglish: 99 words\n[Pause]\nWe review the plan.\n')
        body, slides = load_script(p, 'zh-en')
        self.assertEqual(slides, [1])
        self.assertEqual(body.strip(), 'We review the plan.')
        self.assertFalse(slide_issues(slides))

    def test_bilingual_needs_explicit_layout(self):
        p = self.text('paired.txt', '[Slide 1]\n中文\n[Slide 1]\nEnglish.\n')
        with self.assertRaises(ValueError): load_script(p)

    def test_chinese_cues_are_removed_before_language_check(self):
        for content, order in [
            ('[介绍参会人员]\nWe review [指图] the plan.', None),
            ('[Slide 1]\n中文稿\n[Slide 1]\n[介绍参会人员]\nWe review the plan.', 'zh-en'),
        ]:
            with self.subTest(order=order):
                body, _ = load_script(self.text('cues.txt', content), order)
                self.assertEqual(body.split(), ['We', 'review', 'the', 'plan.'])

    def test_opening_before_slide_blocks_is_reported(self):
        for order in (None, 'zh-en'):
            with self.subTest(order=order):
                p = self.text('opening.txt', 'Opening remarks.\n[Slide 1]\nThe plan.')
                with self.assertRaisesRegex(ValueError, 'before first'):
                    load_script(p, order)

    def test_metadata_and_cues_before_slide_blocks_are_allowed(self):
        p = self.text('metadata.txt', '[介绍参会人员]\nEnglish: 99 words\n[Slide 1]\nThe plan.')
        body, slides = load_script(p)
        self.assertEqual(body.strip(), 'The plan.')
        self.assertEqual(slides, [1])

    def test_malformed_pairs_rejected(self):
        p = self.text('paired.txt', '[Slide 1]\n中文\n[Slide 2]\nEnglish.\n')
        with self.assertRaises(ValueError): load_script(p, 'zh-en')

    def test_wrong_bilingual_order_rejected(self):
        p = self.text('paired.txt', '[Slide 1]\nEnglish.\n[Slide 1]\n中文\n')
        with self.assertRaises(ValueError): load_script(p, 'zh-en')

    def test_invalid_glossary_reports_input_error(self):
        p = self.text('script.txt', 'We review the plan.')
        glossary = self.text('bad.yaml', 'terms: [broken:')
        result = self.cli('lint_speech.py', p, '--glossary', glossary)
        self.assertEqual(result.returncode, 2)
        self.assertIn('Invalid glossary YAML', result.stdout)

    def test_order_and_duplicates_are_separate_errors(self):
        issues = slide_issues([2, 1, 1], [1, 2, 3])
        self.assertEqual(len(issues), 3)
        self.assertTrue(any('out of order' in msg for _, msg in issues))

    def test_selected_scope_and_invalid_ranges(self):
        self.assertEqual(selection('3,5-7', 8), [3, 5, 6, 7])
        for spec in ('0', '9', '3-1', '1,1'):
            with self.assertRaises(ValueError): selection(spec, 8)

    def test_custom_glossary_is_read_and_candidate_warning_is_not_error(self):
        p = self.text('terms.yaml', 'terms:\n  - zh: 测试概念\n    en: selected term\n    abbreviation: ST\nforbidden:\n  - invented slogan\n')
        self.assertFalse(check_terms('ST is supported.', p, '测试概念'))
        issues = check_terms('An invented slogan.', p, '测试概念')
        self.assertEqual(len(issues), 2)
        self.assertTrue(all(level == 'WARN' for level, _ in issues))

    def make_ppt(self):
        from pptx import Presentation
        from pptx.util import Inches
        from PIL import Image
        prs = Presentation()
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        group = slide.shapes.add_group_shape()
        group.shapes.add_textbox(0, 0, Inches(2), Inches(1)).text = 'Nested text'
        table = slide.shapes.add_table(1, 2, 0, Inches(2), Inches(4), Inches(1)).table
        table.cell(0, 0).text = 'Table content'
        png = self.base/'image.png'
        Image.new('RGB', (8, 8), 'white').save(png)
        slide.shapes.add_picture(str(png), 0, Inches(4))
        slide.notes_slide.notes_text_frame.text = 'Speaker notes'
        prs.slides.add_slide(prs.slide_layouts[6])
        p = self.base/'test.pptx'; prs.save(p)
        return p

    def test_nested_text_tables_images_and_notes(self):
        result = extract_deck(self.make_ppt())
        slide = result['slides'][0]
        self.assertIn('Nested text', slide['text'])
        self.assertIn('Table content', slide['text'])
        self.assertEqual(slide['notes'], ['Speaker notes'])
        self.assertEqual(result['slides'][1]['notes_status'], 'absent')
        self.assertEqual(result['status'], 'requires_review')
        self.assertTrue(slide['warnings'])

    def test_notes_failure_is_not_silently_absent(self):
        class BrokenSlide:
            shapes = type('Shapes', (list,), {'title': None})()
            @property
            def has_notes_slide(self): raise RuntimeError('Unreadable notes')
        with patch('pptx.Presentation', return_value=type('Deck', (), {'slides': [BrokenSlide()]})()):
            result = extract_deck('unused')
        self.assertEqual(result['slides'][0]['notes_status'], 'failed')
        self.assertIn('error', result['slides'][0]['warnings'][0])

    def test_alignment_cli_detects_wrong_order(self):
        script = self.text('script.txt', '[Slide 2]\nSecond.\n[Slide 1]\nFirst.\n')
        result = self.cli('align_slides.py', self.make_ppt(), script)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('out of order', result.stdout)

    def test_lint_cli_counts_only_speech_and_discloses_limits(self):
        p = self.text('script.txt', '[Slide 1] Cover\nEnglish: 900 words\n[Pause]\nWe review the plan.\n')
        result = self.cli('lint_speech.py', p)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['word_count'], 4)
        self.assertIn('semantic fidelity', data['not_checked'])

    def test_rehearsal_rejects_empty_and_nonpositive_duration(self):
        p = self.text('empty.txt', '')
        self.assertEqual(self.cli('rehearsal_report.py', p).returncode, 2)
        self.assertEqual(self.cli('rehearsal_report.py', p, '--seconds', '-1').returncode, 2)

    def test_equal_transcript_count_is_not_a_fidelity_pass(self):
        p = self.text('script.txt', 'The dose is acceptable.')
        t = self.text('transcript.txt', 'The dose is unacceptable.')
        result = self.cli('rehearsal_report.py', p, '--transcript', t, '--seconds', '4')
        data = json.loads(result.stdout)
        self.assertEqual(data['word_count_delta'], 0)
        self.assertIn('omitted content', data['not_checked'])
        self.assertNotIn('passed', data)


if __name__ == '__main__': unittest.main()

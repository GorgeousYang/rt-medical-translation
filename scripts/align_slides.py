#!/usr/bin/env python3
"""Check selected-language page membership, duplication and order; not content."""
import argparse, json, sys
from script_utils import load_script, selection, slide_issues

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pptx'); ap.add_argument('script')
    ap.add_argument('--slides', help='Expected scope, e.g. 3,5-7; default entire deck')
    ap.add_argument('--bilingual-order', choices=['zh-en', 'en-zh'])
    a = ap.parse_args()
    try:
        from pptx import Presentation
        count = len(Presentation(a.pptx).slides)
        expected = selection(a.slides, count)
        _, slides = load_script(a.script, a.bilingual_order)
        issues = slide_issues(slides, expected)
    except (ImportError, OSError, ValueError) as e:
        print(json.dumps({'error': str(e)}, ensure_ascii=False)); return 2
    print(json.dumps({'ppt_slide_count': count, 'expected_slides': expected, 'script_slides': slides,
                      'issues': [{'level': l, 'message': m} for l, m in issues],
                      'not_checked': ['translation correspondence', 'facts', 'topic transitions']}, ensure_ascii=False, indent=2))
    return int(bool(issues))
if __name__ == '__main__': sys.exit(main())

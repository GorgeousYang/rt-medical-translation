#!/usr/bin/env python3
"""Script text counts and observed transcript pace; cannot detect omissions or accuracy."""
import argparse, json, sys
from pathlib import Path
from script_utils import load_script, words

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('script'); ap.add_argument('--transcript'); ap.add_argument('--seconds', type=float)
    ap.add_argument('--bilingual-order', choices=['zh-en', 'en-zh'])
    a = ap.parse_args()
    if a.seconds is not None and a.seconds <= 0: ap.error('--seconds must be positive')
    try:
        text, _ = load_script(a.script, a.bilingual_order)
        sw = words(text)
        if not sw: raise ValueError('No English body words found')
        out = {'script_words': len(sw),
               'word_count_basis': 'selected English body text, including optional reading alternatives',
               'not_checked': ['omitted content', 'speech recognition accuracy', 'translation quality']}
        if a.seconds:
            out['actual_seconds'] = a.seconds
        if a.transcript:
            tw = words(Path(a.transcript).read_text(encoding='utf-8-sig'))
            out.update(transcript_words=len(tw), word_count_delta=len(tw)-len(sw))
            if a.seconds: out['transcript_based_wpm'] = round(len(tw)/(a.seconds/60), 1)
    except (OSError, ValueError) as e:
        print(json.dumps({'error': str(e)}, ensure_ascii=False)); return 2
    print(json.dumps(out, ensure_ascii=False, indent=2)); return 0
if __name__ == '__main__': sys.exit(main())

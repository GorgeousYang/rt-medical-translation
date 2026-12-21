#!/usr/bin/env python3
"""Observable text warnings, not a translation quality or fidelity validator."""
import argparse, json, re, sys
from pathlib import Path
from script_utils import load_script, slide_issues, words

def check_terms(text, glossary, source=None):
    import yaml
    try:
        data = yaml.safe_load(Path(glossary).read_text(encoding='utf-8-sig')) or {}
    except yaml.YAMLError as e:
        raise ValueError(f'Invalid glossary YAML: {e}') from e
    if not isinstance(data, dict) or not isinstance(data.get('terms', []), list) or not isinstance(data.get('forbidden', []), list):
        raise ValueError('Glossary must contain optional terms and forbidden lists')
    issues = []
    for phrase in data.get('forbidden', []):
        if phrase.casefold() in text.casefold():
            issues.append(('WARN', f'style phrase to review in context: {phrase}'))
    # A source match only identifies a candidate; it does not prove which sense applies.
    if source:
        for term in data.get('terms', []):
            if not isinstance(term, dict):
                raise ValueError('Each glossary term must be a mapping')
            if term.get('zh') and term['zh'] in source:
                forms = [term.get('en'), term.get('abbreviation'), *term.get('variants', [])]
                if not any(re.search(r'(?<!\w)' + re.escape(f) + r'(?!\w)', text, re.I)
                           for f in forms if f):
                    issues.append(('WARN', f"source term {term['zh']!r}: listed candidate forms not found; check meaning and inflection manually"))
    return issues

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('script', help='UTF-8 plain text, not DOCX/PPTX')
    ap.add_argument('--minutes', type=float)
    ap.add_argument('--require-slides', action='store_true')
    ap.add_argument('--bilingual-order', choices=['zh-en', 'en-zh'])
    ap.add_argument('--source', help='Optional UTF-8 source text for candidate-term warnings')
    ap.add_argument('--glossary', default=str(Path(__file__).parents[1] / 'data' / 'terminology.yaml'))
    a = ap.parse_args()
    if a.minutes is not None and a.minutes <= 0: ap.error('--minutes must be positive')
    try:
        text, slides = load_script(a.script, a.bilingual_order)
        source = Path(a.source).read_text(encoding='utf-8-sig') if a.source else None
        issues = slide_issues(slides)
        if a.require_slides and not slides: issues.append(('ERROR', 'missing [Slide N] blocks'))
        issues += check_terms(text, a.glossary, source)
    except (ImportError, OSError, ValueError) as e:
        print(json.dumps({'error': str(e), 'hint': 'Requires PyYAML; check input layout and file paths'}, ensure_ascii=False))
        return 2
    # Approximate segmentation only; decimals are not sentence boundaries.
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text.strip())
    for i, s in enumerate(sentences, 1):
        if len(words(s)) > 25:
            issues.append(('WARN', f'segment {i} exceeds 25 words; optional listening review, not a limit'))
    total = len(words(text))
    if a.minutes:
        issues.append(('INFO', f'planned {a.minutes} min; reference estimate {total / 130:.2f} min, verify by rehearsal'))
    if re.search(r'(?<!\w)\d+(?:\.\d+)?\s*(?:%|mm\b|Gy\b)', text):
        issues.append(('WARN', 'check spoken readings for symbols and units'))
    print(json.dumps({'slides': slides, 'word_count': total, 'estimated_minutes': round(total/130, 2),
                      'coverage': ['selected-language slide structure', 'approximate English word count', 'candidate terminology/style warnings'],
                      'not_checked': ['semantic fidelity', 'number/unit/currency equivalence', 'discourse-function coverage', 'naturalness', 'visual layout'],
                      'issues': [{'level': level, 'message': msg} for level, msg in issues]}, ensure_ascii=False, indent=2))
    return int(any(level == 'ERROR' for level, _ in issues))

if __name__ == '__main__': sys.exit(main())

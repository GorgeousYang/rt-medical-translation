#!/usr/bin/env python3
"""Extract accessible slide text; report skipped visual content and notes failures."""
import argparse, json, sys
from pathlib import Path

def extract_shapes(shapes, path='', elements=None, warnings=None):
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    if elements is None: elements = []
    if warnings is None: warnings = []
    for i, shape in enumerate(shapes, 1):
        key = f'{path}/{i}'
        try:
            if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
                extract_shapes(shape.shapes, key, elements, warnings)
            elif shape.has_table:
                for ri, row in enumerate(shape.table.rows, 1):
                    for ci, cell in enumerate(row.cells, 1):
                        if cell.text.strip():
                            elements.append({'path': f'{key}/r{ri}c{ci}', 'kind': 'table_cell', 'text': cell.text.strip()})
            elif shape.has_text_frame:
                if shape.text.strip(): elements.append({'path': key, 'kind': 'text', 'text': shape.text.strip()})
            else:
                warnings.append({'path': key, 'kind': str(shape.shape_type),
                                 'message': 'Visual content not transcribed; inspect image/chart/embedded object manually or use OCR as appropriate'})
        except Exception as e:
            warnings.append({'path': key, 'error': str(e), 'message': 'Shape extraction failed'})
    return elements, warnings

def extract_deck(pptx):
    from pptx import Presentation
    prs = Presentation(pptx); rows = []
    for i, slide in enumerate(prs.slides, 1):
        elements, warnings = extract_shapes(slide.shapes)
        notes = []; notes_status = 'absent'
        try:
            if slide.has_notes_slide:
                frame = slide.notes_slide.notes_text_frame
                notes = [frame.text.strip()] if frame and frame.text.strip() else []
                notes_status = 'extracted' if notes else 'empty'
        except Exception as e:
            notes_status = 'failed'; warnings.append({'message': 'Notes extraction failed', 'error': str(e)})
        rows.append({'slide': i, 'title': slide.shapes.title.text if slide.shapes.title is not None else '',
                     'text': [e['text'] for e in elements], 'elements': elements, 'notes': notes,
                     'notes_status': notes_status, 'warnings': warnings})
    return {'slide_count': len(rows), 'slides': rows,
            'status': 'requires_review' if any(r['warnings'] for r in rows) else 'accessible_text_extracted',
            'scope': 'Shape text including nested groups and tables, plus notes body. No OCR, chart-data extraction, or inherited master/layout text. Reading order follows shape-tree order, not visual order.',
            'visual_crosscheck_required': True}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pptx'); ap.add_argument('-o', '--output'); a = ap.parse_args()
    try: result = extract_deck(a.pptx)
    except Exception as e:
        print(json.dumps({'error': str(e), 'hint': 'Requires python-pptx and a readable PPTX'}, ensure_ascii=False)); return 2
    out = json.dumps(result, ensure_ascii=False, indent=2)
    if a.output: Path(a.output).write_text(out, encoding='utf-8')
    else: print(out)
    return 1 if any(r['notes_status'] == 'failed' or any('error' in w for w in r['warnings']) for r in result['slides']) else 0
if __name__ == '__main__': sys.exit(main())

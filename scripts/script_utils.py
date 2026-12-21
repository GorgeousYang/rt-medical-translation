"""Plain-text script selection; no semantic fidelity judgement."""
import re
from pathlib import Path

HEADER = re.compile(r'^\s*\[Slide\s+(\d+)\][^\r\n]*$', re.I | re.M)

def words(s):
    return re.findall(r"\b[A-Za-z]+(?:[-'’][A-Za-z]+)*\b|\b\d+(?:[.,]\d+)*\b", s)

def load_script(path, bilingual_order=None):
    text = Path(path).read_text(encoding='utf-8-sig')
    matches = list(HEADER.finditer(text))
    blocks = [(int(m.group(1)), text[m.end():matches[i+1].start() if i+1 < len(matches) else len(text)])
              for i, m in enumerate(matches)]
    if bilingual_order:
        if not blocks or len(blocks) % 2:
            raise ValueError('Bilingual mode requires paired [Slide N] blocks in declared order')
        selected = []
        for i in range(0, len(blocks), 2):
            if blocks[i][0] != blocks[i+1][0]:
                raise ValueError('Bilingual pair has different slide numbers')
            selected.append(blocks[i + (1 if bilingual_order == 'zh-en' else 0)])
        blocks = selected
    elif re.search(r'[\u4e00-\u9fff]', text):
        raise ValueError('Chinese text detected; supply an English-only export or explicit --bilingual-order')
    body = '\n'.join(b for _, b in blocks) if blocks else text
    if bilingual_order and re.search(r'[\u4e00-\u9fff]', body):
        raise ValueError('Selected body still contains Chinese text; verify declared order or export English only')
    lines = []
    for line in body.splitlines():
        # Ignore known generated statistics and standalone stage cues, never arbitrary prose.
        if re.match(r'^\s*English:\s*\d+\s+words\b', line, re.I):
            continue
        if re.fullmatch(r'\s*\[[^\]]+\]\s*', line):
            continue
        lines.append(line)
    body = '\n'.join(lines)
    body = re.sub(r'\[[^\]\r\n]+\]', '', body)
    return body, [n for n, _ in blocks]

def slide_issues(slides, expected=None):
    issues = []
    if len(slides) != len(set(slides)):
        issues.append(('ERROR', 'duplicate slide block in selected language'))
    if slides != sorted(slides):
        issues.append(('ERROR', 'slide blocks are out of order'))
    if expected is not None:
        missing = [n for n in expected if n not in slides]
        extra = [n for n in slides if n not in expected]
        if missing: issues.append(('ERROR', f'missing selected slides: {missing}'))
        if extra: issues.append(('ERROR', f'unexpected slides: {extra}'))
    return issues

def selection(spec, count):
    if not spec: return list(range(1, count + 1))
    values = []
    for part in spec.split(','):
        ends = part.strip().split('-')
        if len(ends) == 1: values.append(int(ends[0]))
        elif len(ends) == 2:
            a, b = map(int, ends)
            if a > b: raise ValueError('Reversed slide range')
            values.extend(range(a, b + 1))
        else: raise ValueError('Invalid slide selection')
    if not values or len(values) != len(set(values)) or any(n < 1 or n > count for n in values):
        raise ValueError('Slide selection must be unique and within deck bounds')
    return sorted(values)

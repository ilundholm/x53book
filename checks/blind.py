"""Pull a chapter's questions out without their answers, so somebody can solve them cold and then compare.

    python checks/blind.py 8        writes work/blind/ch08/<page>-questions.md and <page>-key.md
"""
import re, sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from outline import BOOK

HIDE = {'hint', 'answer', 'solution', 'evaluation', 'feedback', 'static', 'shortdescription', 'idx'}


def txt(e, hide=HIDE):
    """Readable text: math as $...$, blanks as ____, list items and paragraphs on their own lines."""
    if e.tag in hide:
        return e.tail or ''
    t = e.tag
    inner = (e.text or '') + ''.join(txt(c, hide) for c in e)
    if t == 'm':
        inner = f'${inner.strip()}$'
    elif t in ('md', 'mrow'):
        inner = f' $$ {inner.strip()} $$ '
    elif t == 'fillin':
        inner = '____'
    elif t == 'q':
        inner = f'"{inner}"'
    elif t == 'image':
        d = e.find('shortdescription')
        inner = f'[picture {e.get("source")}: {re.sub(chr(10), " ", "".join(d.itertext())) if d is not None else ""}]'
    elif t == 'interactive':
        d = e.find('shortdescription')
        inner = f'[interactive {e.get("iframe")}: {"".join(d.itertext()) if d is not None else ""}]'
    elif t == 'xref':
        inner = f'<{e.get("ref")}>'
    elif t == 'li':
        inner = f'\n  - {inner.strip()}'
    elif t in ('p', 'title', 'caption'):
        inner = f'{inner.strip()}\n'
    elif t == 'cell':
        inner = f'{inner.strip()} | '
    elif t == 'row':
        inner = f'\n    | {inner.strip()}'
    return inner + (e.tail or '')


def clean(s):
    s = re.sub(r'[ \t]*\n[ \t]*', '\n', s)
    return re.sub(r'\n{2,}', '\n', re.sub(r'[ \t]{2,}', ' ', s)).strip()


def question(x, name):
    q, k = [f'### {name}  ({x.get("label") or x.get("{http://www.w3.org/XML/1998/namespace}id") or "task"})'], [f'### {name}']
    st = x.find('statement')
    q.append(clean(''.join(txt(c) for c in st) if st is not None else ''.join(txt(c) for c in x if c.tag not in ('task', 'title') and c.tag not in HIDE)))
    if st is not None and st.get('correct'):
        q.append('(true or false?)'); k.append('KEY: ' + ('true' if st.get('correct') == 'yes' else 'false'))
    ch = x.find('choices')
    if ch is not None:
        right = []
        for i, c in enumerate(ch.findall('choice')):
            L = 'ABCDEFGH'[i]
            q.append(f'  {L}. ' + clean(txt(c.find('statement'))))
            right += [L] if c.get('correct') == 'yes' else []
            k.append(f'  feedback {L}: ' + clean(''.join(txt(d) for d in c.find('feedback'))))
        k.insert(1, 'KEY: ' + ', '.join(right))
    cs = x.find('cardsort')
    if cs is not None:
        pairs = [(clean(''.join(txt(p) for p in m.findall('premise'))), clean(''.join(txt(r) for r in m.findall('response')))) for m in cs.findall('match')]
        q.append('Match: ' + ' / '.join(sorted(a for a, _ in pairs if a)) + '\nWith: ' + ' / '.join(sorted(b for _, b in pairs if b)))
        k += [f'  {a}  ->  {b}' for a, b in pairs]
    bl = x.find('blocks')
    if bl is not None:
        parts = [clean(txt(b)) for b in bl.findall('block')]
        q.append('Put in order (shown here alphabetically):\n' + '\n'.join('  * ' + p for p in sorted(parts)))
        k.append('KEY order:\n' + '\n'.join(f'  {i}. {p}' for i, p in enumerate(parts, 1)))
    fills = [f.get('answer') for f in x.iter('fillin') if f.get('answer')]
    if fills:
        k.append('KEY: ' + ' ; '.join(fills))
    ev = x.find('evaluation')
    if ev is not None:
        for t in ev.iter('test'):
            n = t.find('numcmp')
            f = t.find('feedback')
            k.append(f'  if {dict(n.attrib) if n is not None else "?"}: ' + (clean(''.join(txt(c) for c in f)) if f is not None else ''))
    for tag in ('hint', 'answer', 'solution'):
        for h in x.findall(tag):
            k.append(f'{tag.upper()}: ' + clean((h.text or '') + ''.join(txt(c) for c in h)))
    return q, k


def main():
    n = int(sys.argv[1])
    ch = BOOK[n - 1]
    out = ROOT / 'work' / 'blind' / f'ch{n:02d}'
    out.mkdir(parents=True, exist_ok=True)
    for path in [s['path'] for s in ch['sections'] if s['drafted']] + ([ch['boss']['path']] if ch['boss']['drafted'] else []):
        root = ET.parse(path).getroot()
        Q, K, count = [f'# {path.stem}'], [f'# {path.stem}'], 0
        for d in root.iter():
            title = lambda e: clean(''.join(e.find('title').itertext())) if e.find('title') is not None else ''
            if d.tag in ('exploration', 'activity', 'investigation', 'example'):
                intro = d.find('introduction')
                Q.append(f'\n## {d.tag}: {title(d)}\n' + (clean(''.join(txt(c) for c in intro)) if intro is not None else ''))
                K.append(f'\n## {d.tag}: {title(d)}')
                items = d.findall('.//task') or [d]
                for i, t in enumerate(items):
                    q, k = question(t, f'{"abcdefghijklmnop"[i]} {title(t)}'); Q += q; K += k; count += 1
            elif d.tag == 'exercises':
                Q.append(f'\n## {title(d)}'); K.append(f'\n## {title(d)}')
                for i, x in enumerate(d.iter('exercise'), 1):
                    q, k = question(x, f'{i} {title(x)}'); Q += q; K += k; count += 1
                    for j, t in enumerate(x.findall('.//task')):
                        q, k = question(t, f'{i}{"abcdefgh"[j]}'); Q += q; K += k
        (out / f'{path.stem}-questions.md').write_text('\n'.join(Q), encoding='utf-8')
        (out / f'{path.stem}-key.md').write_text('\n'.join(K), encoding='utf-8')
        print(f'{path.stem}: {count} questions')
    print('in', out)


main()

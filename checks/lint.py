"""Structure, accessibility and style checks for the drafted sections.   python checks/lint.py [chapter [slug,slug,boss]]"""
import re, sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from outline import BOOK

only = int(sys.argv[1]) if len(sys.argv) > 1 else None
SLUGS = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else None
X = '{http://www.w3.org/XML/1998/namespace}id'
ASSETS = ROOT / 'assets'
BANNED = [r'\u2014', r'<mdash', r'\bobviously\b', r'\bclearly\b', r'\btrivial', r'\bBeckmann\b', r'\bNRICH\b', r'\bno cap\b', r'\bslay\b', r'\brizz\b', r'\bbussin\b',
          r'\bskibidi\b', r'\blowkey\b', r'\bvibe check\b', r'\bdelve\b', r'\btapestry\b', r'\bfr fr\b', r'\byeet\b', r'\bsimply\b', r"\bLet's dive\b", r'\bunlock\b', r'\bfun fact\b']
errs, warns, seen = [], [], {}


def text(e):
    return re.sub(r'\s+', ' ', ''.join(e.itertext())).strip()


def questions(e):
    return [x for x in e.iter('exercise')]


def kind(x):
    for k in ('choices', 'cardsort', 'blocks', 'evaluation', 'areas'):
        if x.find(k) is not None:
            return k
    return 'true/false' if x.find('statement') is not None and x.find('statement').get('correct') else 'open'


def common(p, root, e):
    src = p.read_text(encoding='utf-8')
    for b in BANNED:
        for m in re.finditer(b, src, re.I):
            e(f'avoid "{m.group(0)}": ...{src[max(0, m.start() - 30):m.end() + 20]!r}')
    for el in root.iter():
        for key in ('label', X):
            v = el.get(key)
            if v:
                if seen.get((key, v)) == p:
                    e(f'"{v}" is used twice as a {"label" if key == "label" else "id"}')
                seen[key, v] = p
    for im in root.iter('image'):
        d = im.find('shortdescription')
        if d is None or not text(d):
            e(f'image {im.get("source")} needs a shortdescription')
        elif len(text(d)) > 125:
            e(f'shortdescription over 125 characters: {text(d)[:60]}...')
        if im.get('source') and not (ASSETS / im.get('source')).exists():
            e(f'missing file assets/{im.get("source")}')
    for cs in list(root.iter('cardsort')) + list(root.iter('matches')):       # in print, no answer may sit beside its own match
        got = [r.get('order') for r in cs.iter('response')]
        if sorted(map(str, got)) != sorted(str(k + 1) for k in range(len(got))) or any(g == str(k + 1) for k, g in enumerate(got)):
            e(f'matching question: give the responses order="..." numbers 1 to {len(got)}, mixed up so that none keeps its own place (now {got})')
    for it in root.iter('interactive'):
        f = (it.get('iframe') or '').split('?')[0]
        if not f or not (ASSETS / f).exists():
            e(f'interactive {it.get("label")}: missing file assets/{f}')
            continue
        if it.find('static') is None:
            e(f'interactive {it.get("label")}: needs a <static> version for print')
        if it.find('shortdescription') is None:
            e(f'interactive {it.get("label")}: needs a shortdescription')
        w = (ASSETS / f).read_text(encoding='utf-8')
        if 'selfTest' not in w:
            e(f'{f}: define window.selfTest()')
        if re.search(r'https?://(?!www\.w3\.org)', w):
            e(f'{f}: interactives may not load anything from another site')
    for x in questions(root):
        name = x.get('label') or '?'
        if not x.get('label'):
            e('an exercise has no label')
        ch = x.find('choices')
        if ch is not None:
            c = ch.findall('choice')
            right = [k for k in c if k.get('correct') == 'yes']
            multi = ch.get('multiple-correct') == 'yes'
            if (len(right) < 2 if multi else len(right) != 1):
                e(f'{name}: {len(right)} correct choices')
            if any(k.find('feedback') is None for k in c):
                e(f'{name}: every choice needs feedback')
        if x.find('evaluation') is not None and not x.findall('.//fillin[@answer]'):
            e(f'{name}: the fillin needs an answer')
    for me in list(root.iter('me')) + list(root.iter('men')):
        e('use <md>, not <me>')


def section(p, s, root, e, w):
    if root.tag != 'section' or root.get(X) != s['id']:
        e(f'root must be <section xml:id="{s["id"]}">')
    if text(root.find('title')) != s['title']:
        e(f'title should be "{s["title"]}"')
    if root.find('introduction') is None:
        e('needs an <introduction>')
    if not list(root.iter('exploration')):
        e('needs at least one <exploration> (Play)')
    if not list(root.iter('interactive')):
        e('needs at least one interactive')
    if not list(root.iter('activity')):
        e("needs a Teacher's Lens <activity>")
    if not list(root.iter('idx')):
        e('needs <idx> entries for its vocabulary')
    if not (list(root.iter('definition')) or list(root.iter('theorem')) or list(root.iter('principle')) or list(root.iter('fact'))):
        w('no definition or theorem')
    ex = {text(d.find('title')): d for d in root.findall('exercises')}
    if list(ex) != ['Check Yourself', 'Practice', 'Praxis Practice']:
        e(f'exercises divisions should be Check Yourself, Practice, Praxis Practice; found {list(ex)}')
        return
    ck, pr, px = (questions(ex[k]) for k in ('Check Yourself', 'Practice', 'Praxis Practice'))
    kinds = {kind(x) for x in ck}
    if len(ck) < 5 or 'open' in kinds or len(kinds) < 3:
        e(f'Check Yourself: want 5 or more questions that answer back, of 3 or more kinds; have {len(ck)} of kinds {sorted(kinds)}')
    if len(pr) < 8:
        e(f'Practice: want 8 or more problems, have {len(pr)}')
    for x in pr:
        if kind(x) == 'open' and x.find('solution') is None and x.find('answer') is None and not x.findall('.//task'):
            e(f'{x.get("label")}: needs an answer or solution')
    if not any('\\star' in text(x.find('title')) for x in pr if x.find('title') is not None):
        e('Practice needs one starred problem: <title><m>\\star</m> ...</title>')
    if len(px) < 3 or any(kind(x) not in ('choices', 'evaluation') for x in px):
        e('Praxis Practice: want 3 or more multiple-choice or number questions')
    if not (ROOT / 'checks' / 'math' / f"{s['slug']}.py").exists():
        e(f"needs checks/math/{s['slug']}.py")
    n = len(re.findall(r"[A-Za-z']+", ' '.join(text(c) for c in root if c.tag != 'exercises')))
    if not 700 <= n <= 2300:
        w(f'{n} words before the exercises (aim for 900 to 1800)')


def whole_book(mine):
    """ids and labels must be unique, and links must go somewhere, across every drafted file (whatever chapter is being checked)."""
    where, links = {}, []
    ids = {s['id'] for ch in BOOK for s in ch['sections']} | {ch['id'] for ch in BOOK}
    for p in sorted((ROOT / 'source').glob('ch*/*.ptx')):
        try:
            root = ET.parse(p).getroot()
        except ET.ParseError:
            continue
        for el in root.iter():
            for key in ('label', X):
                v = el.get(key)
                q = where.setdefault((key, v), p) if v else p
                if q != p and (p in mine or q in mine):
                    errs.append(f'{p.parent.name}/{p.name}: {"id" if key == X else "label"} "{v}" is already used in {where[key, v].parent.name}/{where[key, v].name}. Start it with your slug.')
            if el.get(X):
                ids.add(el.get(X))
            if el.tag == 'xref' and el.get('ref'):
                links.append((p, el.get('ref')))
    for p, r in links:
        if r not in ids and p in mine:
            errs.append(f'{p.parent.name}/{p.name}: xref to "{r}", which does not exist')


def main():
    files = lambda ch: [(s['path'], s) for s in ch['sections'] if s['drafted'] and (SLUGS is None or s['slug'] in SLUGS)] + [
        (p, None) for p in ([ch['boss']['path'], ch['boss']['path'].with_name('intro.ptx')] if SLUGS is None or 'boss' in SLUGS else []) if p.exists()]
    whole_book({p for ch in BOOK if only in (None, ch['n']) for p, _ in files(ch)})
    count = 0
    for ch in BOOK:
        if only not in (None, ch['n']):
            continue
        for p, s in files(ch):
            count += 1
            e = lambda m, p=p: errs.append(f'{p.parent.name}/{p.name}: {m}')
            w = lambda m, p=p: warns.append(f'{p.parent.name}/{p.name}: {m}')
            try:
                root = ET.parse(p).getroot()
            except ET.ParseError as err:
                e(f'not valid XML: {err}')
                continue
            common(p, root, e)
            if s:
                section(p, s, root, e, w)
            elif p.name == 'boss-level.ptx':
                if root.get(X) != ch['boss']['id'] or not text(root.find('title')).startswith('Boss Level'):
                    e(f'root must be <section xml:id="{ch["boss"]["id"]}"> titled "Boss Level: ..."')
                if not list(root.iter('exploration')) or not list(root.iter('investigation')):
                    e('needs a big <exploration> and a Teach It <investigation>')
                ex = {text(d.find('title')): len(questions(d)) for d in root.findall('exercises')}
                if ex.get('Mixed Practice', 0) < 8 or ex.get('Praxis Practice', 0) < 6:
                    e(f'want 8 Mixed Practice and 6 Praxis Practice questions; have {ex}')
    for m in warns:
        print('note:', m)
    for m in errs:
        print('LINT', m)
    print(f'lint: {count} files, {len(errs)} problems')
    raise SystemExit(bool(errs))


main()

"""Build and check the book.

    python build.py                  the whole book -> output/web
    python build.py 5                only Chapter 5 is real, the rest are one-line stubs (fast) -> work/ch05/output/web
    python build.py 5 --check        ...then lint, math checks, and the browser checks for that chapter
    python build.py --check          the whole book and every check
    python build.py 5 --check --shots  also saves phone and laptop screenshots to work/ch05/shots (split into readable pieces)

    python build.py 5 --check --open   the same, with every hint, answer and solution open
    python build.py 8 --part a --only number-necklaces,odd-friends,boss    when two people share a chapter: builds in work/ch08-a, and only those
                                    sections are real and checked

Chapters (and parts) build in separate folders, so several can be built at once.
"""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.sax.saxutils import escape
from appendices import main as appendices_main
from outline import BOOK, HERE, main as outline_main

NODE = Path.home() / 'node-v22.12.0-win-x64'
PTX = Path.home() / 'tools' / 'pretext-env' / 'Scripts' / 'pretext.exe'
ENV = dict(os.environ, PATH=f'{NODE};' + os.environ['PATH'], PYTHONUTF8='1', NODE_NO_WARNINGS='1')
def opt(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


PART = opt('--part')
SLUGS = set(opt('--only').split(',')) if opt('--only') else None
mine = lambda slug: SLUGS is None or slug in SLUGS
XML = '<?xml version="1.0" encoding="utf-8"?>\n'


def section_xml(s, real):
    if s['drafted'] and real and mine(s['slug']):
        return f'      <xi:include href="./ch{s["ch"]:02d}/{s["path"].name}"/>'
    return (f'      <section xml:id="{s["id"]}"><title>{escape(s["title"])}</title><p>{escape(s["opens"])}</p>'
            f'<p><em>{escape(s["question"])}</em></p><p>This section is on its way.</p></section>')


def write_main(name, only):
    parts = []
    for ch in BOOK:
        real = only is None or ch['n'] == only
        intro = HERE / 'source' / f"ch{ch['n']:02d}" / 'intro.ptx'
        head = f'      <xi:include href="./ch{ch["n"]:02d}/intro.ptx"/>' if real and intro.exists() else f'      <introduction><p>{escape(ch["sub"])}.</p></introduction>'
        body = [section_xml(s, real) for s in ch['sections']]
        if ch['boss']['drafted'] and real and mine('boss'):
            body.append(f'      <xi:include href="./ch{ch["n"]:02d}/boss-level.ptx"/>')
        parts.append(f'    <chapter xml:id="{ch["id"]}"><title>{escape(ch["title"])}</title>\n' + '\n'.join([head] + body) + '\n    </chapter>')
    text = (XML + '<pretext xml:lang="en-US" xmlns:xi="http://www.w3.org/2001/XInclude">\n  <xi:include href="./docinfo.ptx"/>\n  <book xml:id="book">\n'
            '    <title>Why It Works</title>\n    <subtitle>Mathematics for Elementary Teachers</subtitle>\n    <xi:include href="./frontmatter.ptx"/>\n'
            + '\n'.join(parts) + '\n    <xi:include href="./backmatter.ptx"/>\n  </book>\n</pretext>\n')
    (HERE / 'source' / name).write_text(text, encoding='utf-8', newline='\n')


def build(only):
    tag = '' if only is None else f'ch{only:02d}' + (f'-{PART}' if PART else '')
    name = 'main.ptx' if only is None else f'main-{tag}.ptx'
    write_main(name, only)
    if only is None:
        cwd = HERE
    else:
        cwd = HERE / 'work' / tag
        cwd.mkdir(parents=True, exist_ok=True)
        (cwd / 'project.ptx').write_text(XML + '<project ptx-version="2" source="../../source" publication="../../publication">\n  <targets>\n'
            f'    <target name="web" format="html" source="{name}"><stringparams html.css.extra="external/book.css" html.js.extra="external/book.js"/></target>\n  </targets>\n</project>\n', encoding='utf-8', newline='\n')
    for attempt in range(3):
        r = subprocess.run([str(PTX), 'build', 'web'], cwd=cwd, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        out = re.sub(r'\x1b\[\d+m', '', r.stdout + r.stderr)
        if 'Success!' in out or not re.search(r'PermissionError|WinError|being used by another|Access is denied', out):
            break       # retry only when two builds bumped into each other
    notes = [l for l in out.splitlines() if re.search(r'error|fatal|PTX:(WARN|DEPREC|ERROR)|located|undefined|xref', l, re.I) and 'requirements.txt' not in l and 'without errors' not in l]
    ok = 'Success!' in out
    if ok:                  # the reply to a wrong number nobody expected
        for page in (cwd / 'output' / 'web').glob('sec-*.html'):
            t = page.read_text(encoding='utf-8')
            if '"Incorrect."' in t:
                page.write_text(t.replace('"Incorrect."', '"Not yet. Look back over your steps, and try again."'), encoding='utf-8', newline='\n')
    print(('built ' if ok else 'BUILD FAILED ') + str(cwd / 'output' / 'web'))
    print('\n'.join(notes[:40]))
    return ok, cwd


def run(args):
    r = subprocess.run(args, cwd=HERE, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    known = {'--check', '--shots', '--open', '--part', '--only'}
    extra = [a for a in sys.argv[1:] if a.startswith('-') and a not in known]
    if extra:
        raise SystemExit(f'unknown option {extra[0]}\n{__doc__}')
    nums = [int(a) for a in sys.argv[1:] if a.isdigit()]
    only = nums[0] if nums else None
    outline_main()
    appendices_main()
    ok, cwd = build(only)
    if not ok:
        raise SystemExit(1)
    if only is None:
        import home
        home.main()
    if '--check' not in sys.argv:
        return
    secs = [s for ch in BOOK if only in (None, ch['n']) for s in ch['sections'] if s['drafted'] and mine(s['slug'])]
    pages = [s['id'] for s in secs] + [ch['boss']['id'] for ch in BOOK if only in (None, ch['n']) and ch['boss']['drafted'] and mine('boss')]
    jobs = [[sys.executable, 'checks/lint.py'] + ([str(only)] if only else []) + ([','.join(SLUGS)] if SLUGS else [])]
    jobs += [[sys.executable, str(p)] for s in secs for p in [HERE / 'checks' / 'math' / f"{s['slug']}.py"] if p.exists()]
    jobs += [[sys.executable, str(p)] for ch in BOOK if only in (None, ch['n']) and mine('boss') for p in [HERE / 'checks' / 'math' / f"boss-{ch['n']:02d}.py"] if p.exists()]
    shots = [f for f in ('--shots', '--open') if f in sys.argv]
    web = cwd / 'output' / 'web'
    jobs += [[str(NODE / 'node.exe'), 'checks/browser.js', str(web), *shots, page] for page in pages]      # one page per browser, a few at a time
    bad = 0
    with ThreadPoolExecutor(4) as ex:
        for (code, out), job in zip(ex.map(run, jobs), jobs):
            bad += code != 0
            print(('' if code == 0 else 'FAILED ' + ' '.join(Path(x).name for x in job[1:3]) + '\n') + out)
    print('ALL CHECKS PASS' if not bad else f'{bad} CHECK(S) FAILED')
    raise SystemExit(bool(bad))


if __name__ == '__main__':
    main()

"""The printed version.

    python print_book.py         the whole book -> output/print/Why-It-Works.pdf
    python print_book.py 7       one chapter (the others are one-line stubs) -> work/print-ch07/Why-It-Works.pdf

Hints stay with the questions, and answers and solutions go to the back. The look is in tools/print-style.tex and publication/print.ptx.
Each interactive prints as its paper version (the <static> part). Pictures are turned into PDFs first, because LaTeX can't read SVG.
"""
import re, shutil, subprocess, sys
from pathlib import Path
import build as B
from appendices import main as appendices_main

HERE = B.HERE


def main():
    nums = [int(a) for a in sys.argv[1:] if a.isdigit()]
    only = nums[0] if nums else None
    appendices_main()
    img = HERE / 'work' / 'print' / 'img'
    r = subprocess.run([str(B.NODE / 'node.exe'), 'tools/svg2pdf.js', str(img)], cwd=HERE, env=B.ENV, capture_output=True, text=True, encoding='utf-8')
    print(r.stdout.strip() or r.stderr[-800:])
    name = 'main.ptx' if only is None else f'main-print-ch{only:02d}.ptx'
    B.write_main(name, only)
    src = HERE / 'source'
    back = (src / 'backmatter.ptx').read_text(encoding='utf-8')
    i = back.index('  <xi:include href="./appendix-praxis-map.ptx"/>')
    (src / 'backmatter-print.ptx').write_text(back[:i] + '  <solutions xml:id="all-solutions" divisional="answer solution" project="answer solution" admit="all"><title>Answers and Solutions</title></solutions>\n' + back[i:],
                                              encoding='utf-8', newline='\n')
    name2 = name.replace('main', 'printed-main', 1)
    (src / name2).write_text((src / name).read_text(encoding='utf-8').replace('./backmatter.ptx', './backmatter-print.ptx'), encoding='utf-8', newline='\n')
    cwd = HERE / 'work' / ('print-book' if only is None else f'print-ch{only:02d}')
    cwd.mkdir(parents=True, exist_ok=True)
    (cwd / 'project.ptx').write_text(B.XML + '<project ptx-version="2" source="../../source" publication="../../publication">\n  <targets>\n'
        f'    <target name="tex" format="latex" source="{name2}" publication="print.ptx"/>\n  </targets>\n</project>\n', encoding='utf-8', newline='\n')
    r = subprocess.run([str(B.PTX), 'build', 'tex', '--no-generate'], cwd=cwd, env=B.ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = re.sub(r'\x1b\[\d+m', '', r.stdout + r.stderr)
    tex = cwd / 'output' / 'tex' / name2.replace('.ptx', '.tex')
    if 'Success!' not in out or not tex.exists():
        print(out[-3000:])
        raise SystemExit('the LaTeX step failed')
    t = tex.read_text(encoding='utf-8')
    t, n = re.subn(r'\{(?:external/)?img/([A-Za-z0-9_-]+)\.svg\}', r'{img/\1.pdf}', t)
    t = re.sub(r'\{external/img/([A-Za-z0-9_-]+)\.(png|jpg)\}', r'{img/\1.\2}', t)
    t = t.replace(r'\includegraphics[width=\linewidth', r'\includegraphics[width=\linewidth,height=2.9in,keepaspectratio')
    t = t.replace(r'\begin{document}', (HERE / 'tools' / 'print-style.tex').read_text(encoding='utf-8') + r'\begin{document}', 1)
    run = cwd / 'tex'
    shutil.copytree(img, run / 'img', dirs_exist_ok=True)
    for f in [*(HERE / 'assets' / 'img').glob('*.png'), *(HERE / 'assets' / 'img').glob('*.jpg')]:
        shutil.copy(f, run / 'img' / f.name)
    (run / 'Why-It-Works.tex').write_text(t, encoding='utf-8', newline='\n')
    print(f'{n} pictures placed; running LaTeX')
    for k in range(3 if only is None else 2):
        r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'Why-It-Works.tex'], cwd=run, env=B.ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if r.returncode:
            i = r.stdout.find('\n!')
            print(r.stdout[i:i + 1500] if i > 0 else r.stdout[-1500:])
            raise SystemExit('LaTeX stopped')
    log = r.stdout
    dest = (HERE / 'output' / 'print' if only is None else cwd) / 'Why-It-Works.pdf'
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(run / 'Why-It-Works.pdf', dest)
    print(re.search(r'Output written on .*', log).group(0))
    wide = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt', log)]
    print(f'{len(wide)} lines run past the margin' + (f', the worst by {max(wide):.0f} points' if wide else '') + f'; {log.count("Missing character")} missing characters')
    print(dest)


if __name__ == '__main__':
    main()

"""The home page of the web version: every section's opening line, one tap from the section. Writes output/web/index.html.

    python home.py        (build.py runs it after a full build)
The lines come from outline.py ("how it opens"), so edit them there.
"""
import json, re
from html import escape
from outline import BOOK, HERE

PICTURE = {1: 'ch01-message-1', 2: 'ch02-block-four', 3: 'ch03b-heart', 4: 'ch04-half-done', 5: 'ch05-tree', 6: 'ch06b-film', 7: 'ch07-map', 8: 'ch08-parade', 9: 'ch09-arch-ways', 10: 'ch10b-two-stars',
           11: 'ch11-spinners', 12: 'ch12b-tangram', 13: 'ch13-phones', 14: 'ch14b-moons', 15: 'ch15-statue'}

BOSS = {1: 'A signal arrives from space, written in just four symbols.', 2: 'Some versions of this game can end in a tie. Others never can.',
        3: 'A slideshow of every 5 by 5 picture there is. When does yours come up?', 4: 'Five roommates, one sink, and a rhyme to decide who does the dishes.',
        5: 'Your calendar has had a fraction problem for two thousand years. Fix it.', 6: 'A robot keeps overshooting its charging dock. Where is the dock?',
        7: "Fifty-two hoodies, two buckets of dye, and a sale that isn't what it says.", 8: 'Infinitely many lamps, each one flashing on its own beat.',
        9: 'Sew a quilt with exactly as many squares inside as around the edge.', 10: 'A flyer makes a big claim, and somebody spilled coffee on the evidence.',
        11: 'A fire alarm interrupts the game. How do you split the prize?', 12: 'Fold a sheet of paper, make one straight cut, and open a star.',
        13: 'A buried lunchbox, directions in paces, and no tape measure.', 14: 'Two moons made of nothing but curves. How much is inside them?',
        15: 'Drill a cube until almost nothing is left of it. Now try to wrap it.'}


def tidy(s):
    s = re.sub(r'(?<=\d) x (?=\d)', ' × ', s).replace('8 / 2(2 + 2)', '8 ÷ 2(2 + 2)').replace('-12 dollars', '−12 dollars')
    s = re.sub(r'"([^"]*)"', r'“\1”', s).replace("'", '’')
    return escape(s, quote=False)


CSS = '''
:root{--teal:#1F6670;--dark:#174B52;--rust:#B34A0E;--ink:#23262B;--soft:#5B5F66;--wash:#F4F8F8;--warm:#FEF6F1}
*{box-sizing:border-box}
body{margin:0;font:17px/1.5 "Open Sans","Noto Sans","Segoe UI",Arial,sans-serif;color:var(--ink);background:#fff}
a{color:inherit}
header{background:var(--dark);color:#fff;padding:52px 20px 44px}
.in{max-width:1080px;margin:0 auto}
h1{font-size:clamp(40px,8vw,68px);line-height:1.05;margin:0;letter-spacing:-.5px}
.sub{font-size:20px;margin:8px 0 22px;color:#D5E6E8}
.lead{font-size:clamp(19px,2.6vw,24px);line-height:1.4;max-width:34em;margin:0 0 26px}
.go{display:flex;flex-wrap:wrap;gap:12px}
.btn{font:inherit;font-weight:700;border:2px solid #fff;border-radius:8px;padding:11px 20px;background:transparent;color:#fff;cursor:pointer;text-decoration:none}
.btn.first{background:#fff;color:var(--dark)}
.btn:hover{background:#fff;color:var(--rust)}
:focus-visible{outline:3px solid #F2A65A;outline-offset:3px}
main{padding:14px 20px 60px}
h2.half{font-size:20px;margin:40px 0 4px;color:var(--rust)}
.half+p{margin:0 0 14px;color:var(--soft)}
.ch{display:grid;grid-template-columns:210px 1fr;gap:28px;padding:26px 0;border-top:2px solid #DCE5E6}
.ch img{width:100%;height:150px;object-fit:contain;display:block}
.ch h3{margin:12px 0 0;font-size:22px;line-height:1.2;color:var(--dark)}
.ch h3 a{text-decoration:none}.ch h3 a:hover{text-decoration:underline}
.ch .n{color:var(--rust);font-size:14px;font-weight:700;display:block;margin-bottom:2px}
.ch p{margin:4px 0 0;color:var(--soft);font-size:15px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.card{display:flex;flex-direction:column;justify-content:space-between;gap:12px;text-decoration:none;background:var(--wash);border-left:4px solid var(--teal);border-radius:6px;padding:14px 16px;min-height:112px}
.card:hover{background:#E6F0F1}
.card .t{font-size:14px;font-weight:700;color:var(--teal)}
.card.boss{background:var(--warm);border-color:var(--rust)}.card.boss:hover{background:#FBE6DA}.card.boss .t{color:var(--rust)}
footer{background:var(--wash);padding:28px 20px;color:var(--soft);font-size:15px}
footer a{color:var(--teal);font-weight:700}
@media(max-width:720px){.ch{grid-template-columns:1fr;gap:14px}.ch .who{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:center}.ch img{height:84px}.ch h3{margin:0}}
'''


def main():
    web = HERE / 'output' / 'web'
    out, all_ids = [], []
    for ch in BOOK:
        if ch['n'] == 1:
            out.append('<h2 class="half">Part 1: Numbers and what you can do with them</h2><p>Counting, the four operations, fractions, decimals, negatives, ratios.</p>')
        if ch['n'] == 8:
            out.append('<h2 class="half">Part 2: Patterns, data and shapes</h2><p>Number theory, algebra, statistics, probability, geometry, measurement.</p>')
        cards = []
        for s in ch['sections']:
            all_ids.append(s['id'])
            cards.append(f'<a class="card" href="{s["id"]}.html"><span>{tidy(s["opens"])}</span><span class="t">{ch["n"]}.{s["k"]} {tidy(s["title"])}</span></a>')
        t = re.search(r'<title>Boss Level: (.*?)</title>', ch['boss']['path'].read_text(encoding='utf-8')).group(1)
        cards.append(f'<a class="card boss" href="{ch["boss"]["id"]}.html"><span>{tidy(BOSS[ch["n"]])}</span><span class="t">Boss Level: {tidy(t)}</span></a>')
        out.append(f'<section class="ch"><div class="who"><img src="external/img/{PICTURE[ch["n"]]}.svg" alt=""><div><h3><a href="{ch["id"]}.html"><span class="n">Chapter {ch["n"]}</span>{tidy(ch["title"])}</a></h3>'
                   f'<p>{tidy(ch["sub"])}</p></div></div><div class="cards">{"".join(cards)}</div></section>')
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Why It Works: Mathematics for Elementary Teachers</title>
<style>{CSS}</style></head><body>
<header><div class="in"><h1>Why It Works</h1><p class="sub">Mathematics for Elementary Teachers</p>
<p class="lead">You already know how to do most of this math. Soon a nine-year-old will ask you why it works. Pick a question below that bothers you, and start there.</p>
<div class="go"><a class="btn first" href="sec-mind-reader.html">Start with a mind reader</a><button class="btn" id="any" type="button">Surprise me</button><a class="btn" href="book.html">Contents</a></div></div></header>
<main><div class="in">{"".join(out)}</div></main>
<footer><div class="in"><p><a href="to-the-student.html">To the student</a> &nbsp; <a href="appendix-praxis-map.html">Praxis Map</a> &nbsp; <a href="appendix-instructors.html">For Instructors</a> &nbsp; <a href="appendix-sources.html">Sources and Thanks</a></p>
<p>Working draft, December 2026.</p></div></footer>
<script>var S={json.dumps(all_ids)};document.getElementById('any').onclick=function(){{location.href=S[Math.floor(Math.random()*S.length)]+'.html'}};</script>
</body></html>
'''
    missing = [h for h in re.findall(r'(?:href|src)="([^"#]+)"', html) if not (web / h).exists()]
    if missing:
        raise SystemExit(f'home page links to missing files: {missing}')
    (web / 'index.html').write_text(html, encoding='utf-8', newline='\n')
    print(f'home page: {len(all_ids)} sections, every link works')


if __name__ == '__main__':
    main()

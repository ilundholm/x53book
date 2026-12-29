"""Recomputes Section 4.1 by really dealing and really filling plates, and checks that key values still appear in the source."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch04 as g
from figkit import C

T = (ROOT / 'source' / 'ch04' / 'sharing-or-measuring.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def deal(n, d):                       # every picture, one wing at a time
    p = [0] * d; out = []
    for i in range(n):
        p[i % d] += 1; out.append(tuple(p))
    return out


def fill(n, d):                       # every picture, one plate at a time
    p = []; out = []
    while n >= d:
        n -= d; p.append(d); out.append(tuple(p))
    assert n == 0
    return out


for d in range(1, 20):
    for q in range(1, 20):
        a, b = deal(d * q, d)[-1], fill(d * q, d)[-1]
        assert a == (q,) * d and b == (d,) * q and a[0] == len(b)
assert len(deal(12, 3)) == 12 and len(fill(12, 3)) == 4; has('Dealing took 12 moves, and filling plates took only 4')
both = set(deal(24, 4)) & set(fill(24, 4)); assert both == {(4, 4, 4, 4)} and 24 - 16 == 8; has('4 plates with 4 on each, and 8 wings still')
q = lambda n, d: fill(n, d) and len(fill(n, d))
assert q(91, 7) == 13 and q(30, 5) == 6 and q(20, 4) == 5 and q(150, 2) == 75 and q(150, 75) == 2 and q(18, 3) == 6 and q(24, 6) == 4 and q(60, 20) == 3
assert q(56, 8) == 7 and q(45, 5) == 9 and 45 - 5 == 40 and q(28, 4) == 7 and q(72, 9) == 8 and q(42, 6) == 7 and q(85, 5) == 17 and q(24, 4) == 6 and q(35, 5) == 7
assert q(300, 3) == 100 and q(300, 100) == 3 and q(84, 2) == 42 and q(84, 21) == 4 and 9 * 7 == 63 and q(48, 6) == 8 and q(21, 3) == 7 and q(40, 8) == 5
has('answer="9"', 'answer="63"', 'there are 3 full cars', '12\\div 3=4')
assert len(fill(35, 5)[:3]) == 3 and 3 < 7

# the half-finished picture
o = ''.join(g.half_done()[0].o)
stars = [tuple(map(float, m.split()[0].split(','))) for m in re.findall(r'polygon points="([^"]+)"', o)]
boxes = [tuple(map(float, m)) for m in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', o)]
inside = [sum(x < a < x + w and y < b < y + h for a, b in stars) for x, y, w, h in boxes]
assert inside == [18, 3, 3, 2, 2] and (3, 3, 2, 2) == deal(28, 4)[9] and 28 - 10 == 18; has('halfway through the third trip')

# the rounds picture: 4 rows of 3
o = ''.join(g.rounds()[0].o)
assert o.count('<circle') == 12 and o.count('stroke-dasharray') == 4

# 3 more wings: both answers go up by 1, and no number of extra wings changes only one of them
assert deal(15, 3)[-1] == (5, 5, 5) and fill(15, 3)[-1] == (3,) * 5; has('Both go from 4 to 5')
for m in range(3, 100, 3):
    assert deal(12 + m, 3)[-1][0] - 4 == len(fill(12 + m, 3)[-1]) - 4 == m // 3
assert 3 * 4 == 12 == 4 * 3 and q(12, 4) == 3; has('<m>12\\div 4=3</m>')

# star
early = [d for d in range(1, 101) if 100 % d == 0 and any(s in set(deal(100, d)[:-1]) for s in fill(100, d)[:-1])]
end = [d for d in range(1, 101) if 100 % d == 0 and deal(100, d)[-1] == fill(100, d)[-1]]
assert early == [1, 2, 4, 5] and end == [10] and [d for d in range(1, 101) if 100 % d == 0] == [1, 2, 4, 5, 10, 20, 25, 50, 100]
has('1, 2, 4 and 5 before the end')
print('sharing-or-measuring: math ok')

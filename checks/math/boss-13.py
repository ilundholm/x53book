"""Recomputes the numbers, claims and pictures in the Chapter 13 Boss Level and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch13 as g

T = (ROOT / 'source' / 'ch13' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = F
M = lambda h, m=0: 60 * h + m
# the tape: numbers evenly spaced, one mark for each inch, heels at 8 and 38
(z, u, nums, _), = g.read_rulers('ch13-pace.svg')
s = g.svg('ch13-pace.svg')
heels = sorted(round((g._num(t, 'x1') - z) / u, 2) for t in re.findall(r'<line [^>]*>', s) if f'stroke="{g.C.orange}"' in t)
marks = sorted({round((g._num(t, 'x1') - z) / u, 2) for t in re.findall(r'<line [^>]*>', s) if f'stroke="{g.C.ink}"' in t})
assert nums == [10, 15, 20, 25, 30, 35, 40] and heels == [8, 38] and marks == list(range(7, 43)) and 38 - 8 == 30
# conversions
assert 40 * 30 == 1200 == 12 * 100 and 24 * 30 == 720 == 12 * 60 and 1200 * D('2.54') == 3048 and 720 * D('2.54') == D('1828.8')
assert round(10000 / 30.48) == 328 and round(6000 / 30.48) == 197 and 328 - 100 == 228 and 197 - 60 == 137; has('228 feet', '137 feet')
# the promise
lo, hi = D('29.5'), D('30.5')
assert [40 * lo, 40 * hi, 24 * lo, 24 * hi] == [1180, 1220, 708, 732] and 40 * 24 == 960 and F(960, 144) == 6 + F(2, 3)
dirt = F(960 * 30, 1728); assert 960 * 30 == 28800 and dirt == 16 + F(2, 3) and 6 * dirt == 100 and M(14, 15) - 125 == M(12, 10) and M(14, 15) - 180 == M(11, 15)
has('28{,}800', '12:10 p.m.', '11:15 a.m.')


def hits(q, p):
    return abs(q[0] - 40 * p) <= 5 and abs(q[1] - 24 * p) <= D('3.5')


grid = [(1185 + 10 * i, 711 + 6 * j) for i in range(4) for j in range(4)]
line = [(1185, 711), (1195, 717), (1205, 723), (1215, 729)]
steps = [lo + (hi - lo) * F(k, 4000) for k in range(4001)]
assert all(any(hits(q, p) for q in line) for p in steps) and len(grid) == 16 and 24 / 7 < 4
assert all(any(abs(x - q[0]) <= 5 and abs(y - q[1]) <= D('3.5') for q in grid) for x in range(1180, 1221) for y in range(708, 733))
assert all(F(b, a) == F(24, 40) for a, b in line) and F(1, 10) * 40 == 4 and F(1, 10) * 24 == D('2.4') and 5 * F(24, 40) == 3
assert sum(any(hits(q, p) for q in line[:3]) for p in steps) < len(steps)            # three of these aren't enough
a, b = 3000 / D('100.5'), 3000 / D('99.5')
assert 250 * 12 == 3000 and round(float(a), 2) == 29.85 and round(float(b), 2) == 30.15 and round(float(40 * a)) == 1194 and round(float(40 * b)) == 1206
assert round(float(24 * a), 1) == 716.4 and round(float(24 * b), 1) == 723.6
two = [(1197, D('718.2')), (1203, D('721.8'))]; near = [a + (b - a) * F(k, 2000) for k in range(2001)]
assert all(any(hits(q, p) for q in two) for p in near) and sum(hits((1200, 720), p) for p in near) > .75 * len(near) and not all(hits((1200, 720), p) for p in near)
# the picture of the line
seg = [t for t in re.findall(r'<line [^>]*>', g.svg('ch13-dig-line.svg'))]
v = lambda t: ((g._num(t, 'x1') - 46) / 8.2 + 1180, 708 - (g._num(t, 'y1') - 214) / 8.2, (g._num(t, 'x2') - 46) / 8.2 + 1180, 708 - (g._num(t, 'y2') - 214) / 8.2)
assert all(isclose(x, y, abs_tol=.01) for x, y in zip(v(seg[0]) + v(seg[1]), (1180, 708, 1220, 732, 40 * a, 24 * a, 40 * b, 24 * b)))
# mixed practice
assert 71 - 14 == 57 == 4 * 12 + 9 and F(57, 36) == 1 + F(7, 12)
assert 24 * 3600 == 86400 and 86400 // 4 == 21600; has('21.6 liters')
assert 8 * 47 == 376 == 6 * 60 + 16 and M(18, 30) + 376 == M(24, 46)
few = lambda d, c: min((sum(n) for n in __import__('itertools').product(*[range(d // k + 1) for k in c]) if sum(x * y for x, y in zip(n, c)) == d))
assert 200 - 115 == 85 and few(85, (25, 10, 5)) == 4 and few(85, (10, 5)) == 9
assert 2 * 3 == 6 and 6 * 144 == 864 and F(6, 9) == F(2, 3)
assert 80 * 50 == 4000 == 2 * 2000 and 80 * D('50.5') == 4040 and 79 * D('50.5') == D('3989.5')
assert F(1440, 10) == 144 and F(75, 100) * 24 == 18 and 515 - 240 == 275
# praxis
assert 3 * 16 + 5 == 53 and 3 * 12 + 5 == 41 and F(90000, 3600) == 25 and 90 * 3600 // 1000 == 324 and F(90, 60) == F(3, 2) and 90000 // 60 == 1500; has('answer="53"')
assert 2 * 1728 == 3456 and 2 * 144 == 288 and 24 ** 3 == 13824 == 8 * 1728
assert M(13, 20) - 95 == M(11, 45) and M(13, 20) - 55 == M(12, 25) and M(13, 20) - 45 == M(12, 35) and M(13, 20) - 115 == M(11, 25)
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('boss-13: math ok')

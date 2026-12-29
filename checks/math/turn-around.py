"""Recomputes the numbers, claims and pictures in Section 12.1 and checks that key values still appear in the source."""
import cmath, math, random, re, sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12a as g

T = (ROOT / 'source' / 'ch12' / 'turn-around.ptx').read_text(encoding='utf-8')
T = re.sub(r'<response order="\d+">', '<response>', T)       # the numbers only set the order in print


def has(*xs):
    for x in xs:
        assert x in T, x


def drive(turn, go=1):
    """drive for real: (moves, total turn) when home and facing the starting way"""
    z, h, k = 0, 0, 0
    while True:
        z += go * cmath.exp(1j * math.radians(h)); h += turn; k += 1
        if h % 360 == 0 and abs(z) < 1e-9:
            return k, h


def turns(p):
    """signed left turns around a closed path, y up, by complex division"""
    n = len(p)
    d = [p[(i + 1) % n] - p[i] for i in range(n)]
    return [math.degrees(cmath.phase(d[(i + 1) % n] / d[i])) for i in range(n)]


cross = lambda a, b, c: ((b - a).conjugate() * (c - a)).imag
near = lambda a, b, e=1e-6: abs(a - b) < e

# Play
assert [drive(t) for t in (120, 60, 90, 72, 36)] == [(3, 360), (6, 360), (4, 360), (5, 360), (10, 360)]
assert [drive(t) for t in (144, 135, 160)] == [(5, 720), (8, 1080), (9, 1440)]
for t in range(1, 181):
    k, h = drive(t)
    assert k == 360 // gcd(t, 360) and h % 360 == 0 and h == lcm(t, 360)
has('135^\\circ</m> has 8 points and turns <m>1080', '160^\\circ</m> has 9 points and turns <m>1440')

# 360 has 24 factors, and those fractions of a turn are whole
assert sum(360 % d == 0 for d in range(1, 361)) == 24 and all(360 % d == 0 for d in (2, 3, 4, 5, 6, 8, 9, 10)) and 360 % 7
kind = lambda a: 'acute' if a < 90 else 'right' if a == 90 else 'obtuse' if a < 180 else 'straight' if a == 180 else 'reflex'
assert all(kind(a) == k for k, a in g.KINDS)
for words, f in (('one eighth', F(1, 8)), ('one fourth', F(1, 4)), ('two fifths', F(2, 5)), ('one half', F(1, 2)), ('two thirds', F(2, 3))):
    has(f'<premise>{words} of a full turn</premise><response>{kind(360 * f)}</response>')

# pictures, measured from their own coordinates
W = g.WALK_TRI
inside = [g.angle(W[(i + 1) % 3], W[i], W[i - 1]) for i in range(3)]
assert all(near(a, b) for a, b in zip(inside, (50, 60, 70)))
out = turns([complex(x, -y) for x, y in W])          # turns at corners 1, 2, 0
assert all(near(a, b) for a, b in zip(out, (120, 110, 130)))
svg = lambda n: (ROOT / 'assets' / 'img' / f'ch12-{n}.svg').read_text(encoding='utf-8')
assert all(f'>{x}\u00b0<' in svg('triangle-walk') for x in (50, 60, 70, 110, 120, 130))
d = g.DART
din = [g.angle(d[(i + 1) % 4], d[i], d[i - 1]) for i in range(4)]
assert all(near(a, b) for a, b in zip(din, (30, 270, 20, 40))) and near(sum(din), 360)
dt = turns([complex(x, -y) for x, y in d])
assert all(near(a, b) for a, b in zip(dt, (-90, 160, 140, 150))) and 150 + 160 + 140 - 90 == 360; has('150+160+140-90=360')
assert g.LONG[0] == 40 and g.LONG[2] == 55 and g.LONG[1] > g.LONG[3] and g.PROTRACTOR == 50 and 180 - 50 == 130
assert g.STREETS == 62 and 180 - 62 == 118 and g.READ == 68 and 180 - 68 == 112; has('62^\\circ</m> or <m>118', 'p=112^\\circ</m>, <m>q=68^\\circ</m>, <m>r=112')
def arrows(n):                                        # shafts of the arrows in a saved picture: (start, heading)
    r = []
    for m in re.finditer(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" fill="none" stroke="#23262B" stroke-width="(2.4|3)"', svg(n)):
        x1, y1, x2, y2 = map(float, m.groups()[:4]); r.append(((x1, y1), g.heading((x1, y1), (x2, y2))))
    return r
assert sorted(round(h) % 180 for _, h in arrows('streets')) == [0, 0, 0, 0, 62, 62]
assert sorted(round(h) % 180 for _, h in arrows('read-angles')) == [0, 0, 0, 0, 112, 112]
assert [round(h) for _, h in arrows('long-arms')] == [0, 40, 0, 55] and [round(h) for _, h in arrows('protractor')] == [0, 50]
k = arrows('kinds'); assert [round(k[2 * i + 1][1] - k[2 * i][1]) for i in range(5)] == [40, 90, 125, 180, 250]
assert (max(h % 180 for _, h in arrows('crossing')) - min(h % 180 for _, h in arrows('crossing'))) - 130 < .1

# random triangles, polygons and stars
r = random.Random(1)
pt = lambda: complex(r.random(), r.random())
for _ in range(3000):
    a, b, c = pt(), pt(), pt()
    if cross(a, b, c) < 1e-3:
        continue
    t = turns([a, b, c])
    assert near(sum(t), 360) and all(0 < x < 180 for x in t)
def crosses(a, b, c, e):
    return cross(a, b, c) * cross(a, b, e) <= 0 and cross(c, e, a) * cross(c, e, b) <= 0
dents = seen = zero = 0
for _ in range(20000):
    n = r.randint(4, 7); p = [pt() for _ in range(n)]
    if any(crosses(p[i], p[(i + 1) % n], p[j], p[(j + 1) % n]) for i in range(n) for j in range(i + 2, n) if (j + 1) % n != i):
        zero += n == 4 and near(sum(turns(p)), 0)
        continue
    t = turns(p); s = sum(t); seen += 1
    assert near(abs(s), 360)
    if s < 0: t = [-x for x in t]
    dents += any(x < 0 for x in t)
    assert near(sum(180 - x for x in t), (n - 2) * 180)
assert seen > 1000 and dents > 500 and zero > 1000
for _ in range(500):                                  # lopsided five-pointed stars: five points around a rough circle, joined every second one
    a = sorted(360 * i / 5 + r.uniform(-14, 14) for i in range(5))
    p = [r.uniform(.85, 1.15) * cmath.exp(1j * math.radians(x)) for x in a]
    t = turns([p[2 * i % 5] for i in range(5)])
    assert near(sum(t), 720) and near(sum(180 - x for x in t), 180) and all(x > 0 for x in t)
assert 5 * 180 - 720 == 180 and 180 - 144 == 36
assert 360 / 8 == 45 and 180 - 45 == 135 == 6 * 180 / 8 and 6 * 180 == 1080; has('1080^\\circ\\div 8=135')

# exercises
assert 360 / 9 == 40 and 180 - 40 == 140 and 180 / 9 == 20
assert 180 - 37 == 143 and 90 - 37 == 53 and 2 * (37 + 143) == 360
assert 180 - 35 - 80 == 65 and 35 + 80 == 115 and 360 - 115 == 245
assert F(10, 60) * 360 == 60 and F(10, 720) * 360 == 5 and 2 * 30 + 5 - 60 == 5
assert drive(50) == (36, 1800) and drive(75) == (24, 1800) and 1800 // 360 == 5; has('36 moves and 5 full turns; 24 moves and 5 full turns')
assert (50 + 60, 50 + 70, 60 + 70) == (110, 120, 130)
z = 0
for go, h in ((5, 0), (2, 180)):
    z += go * cmath.exp(1j * math.radians(h))
assert near(z, 3)
assert 180 - 74 == 106 and [74, 106, 74, 106].count(106) * 2 == 4 and 180 - 105 == 75
s = 100 + 95 + 120 + 85
assert s == 400 and 540 - s == 140 and 900 - s == 500 and 720 - s == 320 and 36 * 10 == 360
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('turn-around: math ok')

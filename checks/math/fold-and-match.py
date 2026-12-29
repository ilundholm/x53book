import re
"""Recomputes the symmetry claims, numbers and pictures in Section 12.4, and checks that key values still appear in the source."""
import itertools, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12b as g

T = (ROOT / 'source' / 'ch12' / 'fold-and-match.ptx').read_text(encoding='utf-8')
T = re.sub(r'<response order="\d+">', '<response>', T)       # the numbers only set the order in print


def has(*xs):
    for x in xs:
        assert x in T, x


def symmetries(polys):
    """(fold angles, order) of a figure: try every line and turn (in half degrees, and through every pair of corners) and compare corners"""
    pts = [p for q in polys for p in q]
    c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    polys = [[(x - c[0], y - c[1]) for x, y in q] for q in polys]
    key = lambda q: frozenset(frozenset((round(x, 4) + 0.0, round(y, 4) + 0.0) for x, y in p) for p in q)
    home = key(polys)
    hs = [math.degrees(math.atan2(y, x)) for q in polys for x, y in q if math.hypot(x, y) > 1e-9]
    lines = {round(a, 5) % 180 for a in hs} | {round((a + b) / 2, 5) % 180 for a in hs for b in hs} | {round((a + b) / 2 + 90, 5) % 180 for a in hs for b in hs}
    turns = {round(a - b, 5) % 360 for a in hs for b in hs}
    F = sorted({round(a, 3) % 180 for a in lines if key([[g.flip(p, a) for p in q] for q in polys]) == home})
    R = sorted({round(a, 3) % 360 for a in turns if key([[g.turn(p, a) for p in q] for q in polys]) == home})
    return F, len(R)


# regular polygons, rectangle, square, parallelogram, triangles, rhombus
reg = lambda n: [[(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]]
for n in (3, 4, 5, 6, 8, 9, 10):
    F, o = symmetries(reg(n)); assert len(F) == n and o == n, (n, F, o)
def par(a, b, t): return [[(0, 0), (a, 0), (a + b * g.cos(t), b * g.sin(t)), (b * g.cos(t), b * g.sin(t))]]
def count(p): F, o = symmetries(p); return len(F), o
assert count(par(4, 7, 90)) == (2, 2) and count(par(3, 8, 90)) == (2, 2) and count(par(4, 4, 90)) == (4, 4)
assert count(par(3, 8, 50)) == (0, 2) and count(par(5, 5, 50)) == (2, 2) and count([g.LEAN]) == (0, 2)
for a, b, t in itertools.product((3, 5), (4, 7, 9), range(20, 90, 7)): assert count(par(a, b, t)) == (0, 2)
assert count([[(-1.5, 0), (1.5, 0), (0, math.sqrt(25 - 2.25))]]) == (1, 1)
has('<premise>a 4 by 7 rectangle</premise><response>2</response>', '<premise>a triangle with sides 5, 5 and 3</premise><response>1</response>', '<premise>an equilateral triangle</premise><response>3</response>')
# the invented logos
assert {k: count(v) for k, v in g.LOGOS.items()} == {'A': (1, 1), 'B': (0, 3), 'C': (2, 2), 'D': (0, 2)}
has('A: 1 line, no rotational symmetry. B: no lines, order 3. C: 2 lines, order 2. D: no lines, order 2.')
assert abs(symmetries(g.LOGOS['A'])[0][0] - 65) < .01 and symmetries(g.LOGOS['C'])[0] == [0, 90]
# hexagon answers
L = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)]; tall = [(0, -1), (1, 0), (1, 2), (0, 5), (-1, 2), (-1, 0)]
long = [(-3, 0), (-2, -1), (2, -1), (3, 0), (2, 1), (-2, 1)]; slid = [(-3, 0), (-2.5, -1), (1.5, -1), (3, 0), (2.5, 1), (-1.5, 1)]
assert [count([h]) for h in (L, tall, long, slid)] == [(1, 1), (1, 1), (2, 2), (0, 2)]

# every set of flips and turns of the square that can be kept at once
mul = lambda p, q: (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])
up, level, back, fwd, half, quarter = (-1, 0, 0, 1), (1, 0, 0, -1), (0, 1, 1, 0), (0, -1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0)
def close(s):
    s = set(s) | {(1, 0, 0, 1)}
    while True:
        t = s | {mul(a, b) for a in s for b in s}
        if t == s: return s
        s = t
folds = {up, level, back, fwd}
assert close([up, level]) == {(1, 0, 0, 1), up, level, half} and close([back, fwd]) & folds == {back, fwd} and half in close([back, fwd]) and quarter not in close([back, fwd])
assert len(close([up, back])) == 8 and len(close(folds)) == 8; has('One tap paints 8 triangles')
for k in range(7):
    for s in itertools.combinations((up, level, back, fwd, half, quarter), k):
        c = close(s); f = len(c & folds); assert f != 3 and not (f and quarter in c and f < 4) and (f < 2 or half in c)
# the flags
assert [g.flip(g.flip(p, 90), 0) for p in g.FLAG] and all(math.dist(g.flip(g.flip(p, 90), 0), g.turn(p, 180)) < 1e-9 for p in g.FLAG)
assert count([g.FLAG]) == (0, 1)
# partners: perpendicular, halfway
for p in g.FISH:
    q = g.flip(p, g.MIRROR); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    assert abs(m[0] * g.sin(g.MIRROR) - m[1] * g.cos(g.MIRROR)) < 1e-9 and abs((q[0] - p[0]) * g.cos(g.MIRROR) + (q[1] - p[1]) * g.sin(g.MIRROR)) < 1e-9
# which move takes A to B: only the quarter turn left
norm = lambda F: frozenset((round(x - min(a for a, _ in F), 6) + 0.0, round(y - min(b for _, b in F), 6) + 0.0) for x, y in F)
B = norm([g.turn(p, 90) for p in g.FLAG]); assert B not in (norm(g.FLAG), norm([g.flip(p, 90) for p in g.FLAG]), norm([g.turn(p, 180) for p in g.FLAG]))
# shading
S = set(g.SHADED); full = {q for x, y in S for q in ((x, y), (4 - x, y), (x, 4 - y), (4 - x, 4 - y))}
assert len(full - S) == 10; has('<m>3+3+3+1=10</m>', '<answer><p>10</p></answer>')
# tags
up_ = {'0': '0', '1': '1', '8': '8', '6': '9', '9': '6'}
rd = {n: int(''.join(up_[d] for d in reversed(str(n)))) for n in range(10, 100) if set(str(n)) <= set(up_)}
ok = {n: m for n, m in rd.items() if 10 <= m <= 99}
same = sorted(n for n, m in ok.items() if m == n); risky = {n for n, m in ok.items() if m != n}
assert same == [11, 69, 88, 96] and len(risky) == 12 and len(ok) == 16
assert {frozenset((n, ok[n])) for n in risky} == {frozenset(x) for x in ((16, 91), (18, 81), (19, 61), (66, 99), (68, 89), (86, 98))}; has('12 are risky. The tags 11, 69, 88 and 96', '68 and 89, and 86 and 98')
# numbers
assert 360 / 5 == 72 and 180 - 72 == 108 and 360 / 9 == 40 and 180 - 40 == 140 and 360 / 8 == 45 and 360 / 6 == 60; has('answer="72"', 'answer="40"')
# exactly two lines: flipping line at angle k across the line at 0 gives -k; only perpendicular ones survive
assert [k for k in range(1, 180) if (-k) % 180 == k] == [90]
print('fold-and-match: math ok')

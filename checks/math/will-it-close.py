"""Recomputes the numbers, claims and pictures in Section 12.2 and checks that key values still appear in the source."""
import math, re, sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12a as g

T = (ROOT / 'source' / 'ch12' / 'will-it-close.ptx').read_text(encoding='utf-8')
T = re.sub(r'<response order="\d+">', '<response>', T)       # the numbers only set the order in print


def has(*xs):
    for x in xs:
        assert x in T, x


near = lambda a, b, e=1e-6: abs(a - b) < e


def closes(a, b, c):
    """by construction: do circles of radius b and c around the ends of a base a cross off the line? (exact)"""
    a, b, c = map(F, (a, b, c))
    x = (a * a + b * b - c * c) / (2 * a)
    return b * b - x * x > 0


def fate(*s):
    s = sorted(map(F, s))
    return 'triangle' if closes(s[2], s[0], s[1]) else 'flat' if s[0] + s[1] == s[2] else 'neither'


# the theorem, and "check only the longest", by brute force
for a in range(1, 16):
    for b in range(1, 16):
        for c in range(1, 16):
            m = max(a, b, c)
            assert closes(a, b, c) == (a + b + c - m > m) == (a + b > c and b + c > a and a + c > b)
assert fate(5, 10, 5) == 'flat'
n = [closes(a, b, 200 - a - b) for a in range(1, 199) for b in range(1, 200 - a)]        # every straw, in millimeters
assert len(n) == 19701 and sum(n) == 4851 and abs(sum(n) / len(n) - .25) < .005; has('about 25%')
assert fate(10, 6, 7) == 'triangle' and fate(10, 3, 4) == 'neither' and g.ARCS == ((10, 6, 7), (10, 3, 4))
third = [k for k in range(1, 400) if closes(7, 4, F(k, 10))]
assert third == list(range(31, 110)); has('Anything between 3 cm and 11 cm works')

# kinds of triangles
def by_angles(p):
    a = sorted(g.angle(*[p[(i + j) % 3] for j in (1, 0, 2)]) for i in range(3))
    a = [min(x, 360 - x) for x in a]; assert near(sum(a), 180)
    return 'right' if near(max(a), 90) else 'obtuse' if max(a) > 90 else 'acute'
def by_lengths(p):
    d = sorted(math.dist(p[i], p[i - 1]) for i in range(3)); same = sum(near(d[i], d[i + 1]) for i in range(2))
    return ('scalene', 'isosceles', 'equilateral')[same]
assert len(g.SEVEN) == 7 and not any(k[1] == 'equilateral' and k[0] != 'acute' for k in g.SEVEN)
for (ang, side), (c, b, a) in g.SEVEN.items():
    p = g.by_sides((0, 0), c, b, a)
    assert (by_angles(p), by_lengths(p)) == (ang, side)
found = set()
for a in range(1, 14):
    for b in range(a, 14):
        for c in range(b, 14):
            if closes(c, a, b):
                s = c * c - a * a - b * b
                found.add(('right' if s == 0 else 'obtuse' if s > 0 else 'acute', ('scalene', 'isosceles', 'equilateral')[(a == b) + (b == c)]))
assert found | {('right', 'isosceles')} == set(g.SEVEN)            # (1, 1, root 2) needs an irrational side
f = g.by_sides((0, 0), *g.FOLD); assert near(g.angle(f[1], f[0], f[2]), g.angle(f[2], f[1], f[0]))
for d, name in (((60, 60, 60), 'equilateral'), ((90, 45, 45), 'right and isosceles'), ((100, 40, 40), 'obtuse and isosceles'), ((30, 60, 90), 'right and scalene'), ((50, 60, 70), 'acute and scalene')):
    assert sum(d) == 180
    p = g.by_angles((0, 0), 5, d[0], d[1])
    side = by_lengths(p); want = side if side == 'equilateral' else f'{by_angles(p)} and {side}'
    assert want == name; has('<premise><m>' + ', '.join(f'{x}^\\circ' for x in d) + f'</m></premise><response>{name}</response>')

# lens: straw sets
assert all(fate(*t) == 'triangle' for t in combinations((5, 6, 7, 8), 3))
assert [fate(*t) for t in ((2, 3, 4), (3, 4, 6), (2, 3, 6), (2, 4, 6))] == ['triangle', 'triangle', 'neither', 'flat'] and len(list(combinations((2, 3, 4, 6), 3))) == 4
assert fate(3, 4, 8) == 'neither'

# check yourself
assert [fate(*t) for t in ((9, 5, 5), (4, 7, 11), (3, 8, 6), (2, 2, 5), (F(1, 2), F(3, 4), 1))] == ['triangle', 'flat', 'triangle', 'neither', 'triangle'] and F(1, 2) + F(3, 4) == F(5, 4)
ok = [k for k in range(1, 40) if closes(9, 5, k)]; assert max(ok) == 13 and 9 in ok and 5 in ok
assert (180 - 104) / 2 == 38 and 180 - 104 == 76
# practice
assert [fate(*t) for t in ((6, 8, 13), (6, 8, 14), (10, 10, 1), (F(5, 2), F(7, 2), 7))] == ['triangle', 'flat', 'triangle', 'neither']
P = {k: [(x, -y) for x, y in v] for k, v in g.GRID3.items()}
assert {k: (by_lengths(v), by_angles(v)) for k, v in P.items()} == {'P': ('isosceles', 'acute'), 'Q': ('isosceles', 'right'), 'R': ('scalene', 'obtuse')}
(a, b, c) = g.GRID3['R']; assert (b[0] - a[0], c[0] - b[0], c[1] - b[1], c[0] - a[0]) == (2, 3, 2, 5)
assert (12 - 5, 12 + 5) == (7, 17) and fate(4, 4, 9) == 'neither' and fate(4, 9, 9) == 'triangle'
assert (180 - 40) / 2 == 70 and 180 - 80 == 100
tri = lambda n: [(a, b, n - a - b) for a in range(1, n) for b in range(a, n) if n - a - b >= b and closes(n - a - b, a, b)]
assert tri(12) == [(2, 5, 5), (3, 4, 5), (4, 4, 4)] and tri(4) == [] and tri(3) == [(1, 1, 1)]; has('2, 5, 5 and 3, 4, 5 and 4, 4, 4')
# frames: a brace count of n-3 makes 2n-3 bars on n joints, exactly enough to be rigid in the plane; test the rank for a fan
def rank(M):
    M = [[F(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            k = M[i][c] / M[r][c]; M[i] = [x - k * y for x, y in zip(M[i], M[r])]
        r += 1
    return r
def rigid(n, braces):
    q = [(i, i * i) for i in range(n)]                # joints on a parabola: a polygon with no dents
    rows = []
    for i, j in [(i, (i + 1) % n) for i in range(n)] + braces:
        row = [0] * (2 * n); dx, dy = q[i][0] - q[j][0], q[i][1] - q[j][1]
        row[2 * i], row[2 * i + 1], row[2 * j], row[2 * j + 1] = dx, dy, -dx, -dy; rows.append(row)
    return rank(rows) == 2 * n - 3
for n in range(4, 8):
    fan = [(0, j) for j in range(2, n - 1)]; assert len(fan) == n - 3 and rigid(n, fan) and not rigid(n, fan[1:])
    diag = [(i, j) for i, j in combinations(range(n), 2) if (j - i) % n not in (1, n - 1)]
    assert not any(rigid(n, list(s)) for s in combinations(diag, n - 4))
# the board: middle triangle is 1/4 of the whole
area = lambda p, q, r: abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) / 2
A, B, D = (0, 0), (2, 0), (1, 2); m = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in ((A, B), (B, D), (A, D))]
assert area(*m) / area(A, B, D) == .25
# Praxis
assert [fate(*t) for t in ((5, 5, 5), (8, 3, 9), (12, 1, 12), (6, 15, 8))] == ['triangle'] * 3 + ['neither'] and 25 + 65 == 90
ok = [k for k in range(1, 40) if closes(10, 7, k)]; assert min(ok) == 4 and max(ok) == 16
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('will-it-close: math ok')

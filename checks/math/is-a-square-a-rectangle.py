"""Recomputes the numbers, claims and pictures in Section 12.3 and checks that key values still appear in the source."""
import math, re, sys
from itertools import permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12a as g

T = (ROOT / 'source' / 'ch12' / 'is-a-square-a-rectangle.ptx').read_text(encoding='utf-8')
T = re.sub(r'<response order="\d+">', '<response>', T)       # the numbers only set the order in print


def has(*xs):
    for x in xs:
        assert x in T, x


sub = lambda a, b: (b[0] - a[0], b[1] - a[1])
crs = lambda u, v: u[0] * v[1] - u[1] * v[0]
dot = lambda u, v: u[0] * v[0] + u[1] * v[1]


def names(p):
    """exact names of a lattice quadrilateral, or None if it isn't one (crossed, flat corner)"""
    e = [sub(p[i], p[(i + 1) % 4]) for i in range(4)]
    if any(crs(e[i], e[(i + 1) % 4]) == 0 for i in range(4)):
        return None
    s = lambda a, b, c: (crs(sub(a, b), sub(a, c)) > 0) - (crs(sub(a, b), sub(a, c)) < 0)
    on = lambda a, b, c: s(a, b, c) == 0 and min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    for a, b, c, d in ((p[0], p[1], p[2], p[3]), (p[1], p[2], p[3], p[0])):
        if (s(a, b, c) * s(a, b, d) < 0 and s(c, d, a) * s(c, d, b) < 0) or on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b):
            return None
    L = [dot(v, v) for v in e]
    par = [crs(e[0], e[2]) == 0, crs(e[1], e[3]) == 0]
    sq = all(dot(e[i], e[(i + 1) % 4]) == 0 for i in range(4)); eq = len(set(L)) == 1
    n = {'quadrilateral'}
    if any(par): n.add('trapezoid')
    if all(par): n.add('parallelogram')
    if (L[0] == L[1] and L[2] == L[3]) or (L[1] == L[2] and L[3] == L[0]): n.add('kite')
    if sq: n.add('rectangle')
    if eq: n.add('rhombus')
    if sq and eq: n.add('square')
    return frozenset(n)


# every quadrilateral on a 6 by 6 grid of points: which sets of names happen, and which facts hold?
pts = list(product(range(6), repeat=2))
seen, best = {}, {}
for a in pts[:12]:
    for b, c, d in permutations(pts, 3):
        if a in (b, c, d): continue
        n = names((a, b, c, d))
        if n is None: continue
        seen.setdefault(n, (a, b, c, d))
        e = [sub(x, y) for x, y in ((a, b), (b, c), (c, d), (d, a))]
        rights = sum(dot(e[i], e[(i + 1) % 4]) == 0 for i in range(4))
        if len(n) == 4 and 'rectangle' in n: assert rights == 4
        if 'rhombus' in n and rights: assert 'square' in n
        if 'parallelogram' in n and rights: assert 'rectangle' in n
assert len(seen) == 7 and 2 ** 7 == 128; has('There are only 7', '2^7=128')
# those seven sets are exactly what the family tree predicts
up = {k: {k} for k in g.FAMILY}
for _ in range(7):
    for a, b in g.ARROWS: up[b] |= up[a]
assert {frozenset(v) for v in up.values()} == set(seen)
assert len(up['square']) == 7 and up['rhombus'] == {'rhombus', 'kite', 'parallelogram', 'trapezoid', 'quadrilateral'}; has('answer="5"')
S = set(seen)
assert any('rhombus' in n and 'square' not in n for n in S) and any('trapezoid' in n and 'parallelogram' not in n for n in S)       # orders (i), (iii)
assert not any('rectangle' in n and 'parallelogram' not in n for n in S) and not any({'rectangle', 'kite'} <= n and 'square' not in n for n in S)
assert not any({'kite', 'trapezoid'} <= n and 'rhombus' not in n for n in S)
status = lambda x, y: {y in n for n in S if x in n}
assert status('square', 'kite') == {True} and status('rectangle', 'rhombus') == {True, False} and status('rhombus', 'parallelogram') == {True}
assert status('trapezoid', 'rectangle') == {True, False} and status('kite', 'rhombus') == {True, False} and status('square', 'rhombus') == {True}
assert status('parallelogram', 'rectangle') == {True, False} and status('parallelogram', 'square') == {True, False} and status('parallelogram', 'trapezoid') == {True}
assert 360 - 3 * 90 == 90 and 4 * 90 == 360
# order from wide to narrow: each really includes the next, and the blocks are in that order
order = re.findall(r'<block order="\d"><p>(\w+)s</p></block>', T)
assert order == ['quadrilateral', 'trapezoid', 'parallelogram', 'rectangle', 'square']
assert all(status(b, a) == {True} and status(a, b) == {True, False} for a, b in zip(order, order[1:]))
# clues
for clue, want in (('four equal sides', 'rhombus'), ('four right angles', 'rectangle'), ('two pairs of parallel sides', 'parallelogram'), ('one pair of parallel sides, and maybe more', 'trapezoid'), ('a rectangle with two neighboring sides equal', 'square')):
    has(f'<premise>{clue}</premise><response>{want}</response>')

# pictures
top = lambda n: max(n, key=lambda k: len(up[k]))
assert {k: top(names(v)) for k, v in g.GRID4.items()} == {'E': 'rectangle', 'F': 'square', 'G': 'parallelogram', 'H': 'trapezoid'}
E = g.GRID4['E']; assert [sub(E[0], E[1]), sub(E[1], E[2])] == [(2, -1), (2, 4)]; has('2 across and 1 down', '2 across and 4 up')
G = g.GRID4['G']; assert [sub(G[0], G[1]), sub(G[1], G[2])] == [(3, -1), (1, 2)]
F = g.GRID4['F']; assert {tuple(sorted(map(abs, sub(F[i], F[(i + 1) % 4])))) for i in range(4)} == {(1, 3)}
for k, (c, p) in g.FAMILY.items():                    # the little shapes in the tree
    if k == 'rhombus': assert math.dist(p[0], p[1]) == math.dist(p[1], p[2]) == 25 == math.dist(p[3], p[0]) and names(p) == frozenset(up[k])
    else: assert names(p) == frozenset(up[k]), k
L = g.ELL; ang = [g.angle((L[(i + 1) % 6][0], -L[(i + 1) % 6][1]), (L[i][0], -L[i][1]), (L[i - 1][0], -L[i - 1][1])) for i in range(6)]
assert sorted(round(a) for a in ang) == [90] * 5 + [270] and 4 * 180 - 5 * 90 == 270
for k, a in ((3, 60), (5, 108), (6, 120), (8, 135), (10, 144)):
    p = g.reg((0, 0), 10, k); m = g.angle(p[1], p[0], p[-1]); m = min(m, 360 - m)
    assert abs(m - a) < 1e-9 and 180 - 360 / k == a == (k - 2) * 180 / k
assert 3 * 108 == 324 and 360 - 324 == 36 and [k for k in range(3, 100) if 360 % ((k - 2) * 180 / k) == 0] == [3, 4, 6]; has('324^\\circ', 'gap of <m>36^\\circ')
assert 360 / 6 == 60 and 8 * 180 == 1440 and 70 + 110 == 80 + 100 == 180
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('is-a-square-a-rectangle: math ok')

import re
"""Recomputes the numbers, claims and pictures in Section 12.5, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12b as g

T = (ROOT / 'source' / 'ch12' / 'treasure-map.ptx').read_text(encoding='utf-8')
T = re.sub(r'<response order="\d+">', '<response>', T)       # the numbers only set the order in print
sys.setrecursionlimit(10 ** 6)


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(Fr(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))), 2))


pr = lambda p: f'({p[0]}, {p[1]})'
sub = lambda a, b: (b[0] - a[0], b[1] - a[1])
sq = lambda v: v[0] ** 2 + v[1] ** 2


# the hunt: how many rectangles, and how many holes in the worst case with perfect play. x and y are separate games played with the same holes.
def worst(N, first=None):
    ans = lambda l, r, p: 0 if p < l else 1 if p == l else 2 if p < r else 3 if p == r else 4

    @lru_cache(None)
    def f(S, start=None):
        if len(S) == 1:
            return 0
        best = 99
        for p in (range(N) if start is None else [start]):
            d = {}
            for I in S:
                d.setdefault(ans(*I, p), set()).add(I)
            if len(d) == 1:
                continue
            m = 0
            for v in sorted(d.values(), key=len, reverse=True):
                m = max(m, f(frozenset(v)))
                if m + 1 >= best:
                    break
            best = min(best, m + 1)
            if best == 1:
                break
        return best
    return f(frozenset(combinations(range(N), 2)), first)


assert worst(11) == 4 and worst(7) == 3 and [i for i in range(11) if worst(11, i) == 4] == [3, 7] and worst(11, 5) == 5; has('<em>never</em> needs more than 4 holes', '3 always do for the small map')
assert len(list(combinations(range(-5, 6), 2))) ** 2 == 3025 == 55 * 55 and len(list(combinations(range(7), 2))) ** 2 == 441 == 21 * 21
assert sum(1 for a in range(11) for b in range(a) for c in range(11) for d in range(c)) == 3025
has('3,025', r'55\times 55=3025', r'21\times 21=441', r'5\times 5=25')

left = lambda p: max(sum(1 for l, r in combinations(range(-5, 6), 2) if k(l, r)) for k in (lambda l, r: p < l, lambda l, r: p == l, lambda l, r: l < p < r, lambda l, r: p == r, lambda l, r: p > r))
assert left(0) == 25 and left(2) == left(-2) == 21; has(r'25\times 25=625', '<m>(2, 2)</m>, and no answer leaves more than')
# moves
flipy, flipx, trade = (lambda p: (-p[0], p[1])), (lambda p: (p[0], -p[1])), (lambda p: (p[1], p[0]))
near = lambda a, b: math.dist(a, b) < 1e-9
for p in [(x, y) for x in range(-4, 5) for y in range(-4, 5)]:
    assert near(flipy(p), g.flip(p, 90)) and near(flipx(p), g.flip(p, 0)) and near(trade(p), g.flip(p, 45))
    assert near(flipx(flipy(p)), g.turn(p, 180)) and near(flipy(trade(p)), g.turn(p, 90)) and near(trade(flipy(p)), g.turn(p, -90))
assert flipy(trade((6, 2))) == (-2, 6); has('<m>(6, 2)</m> goes to <m>(-2, 6)</m>', '<m>(-y, x)</m>')
s = (3, -5)
for name, q in (('reflect across the <m>y</m>-axis', flipy(s)), ('reflect across the <m>x</m>-axis', flipx(s)), ('half turn around the origin', (-3, 5)), ('trade the coordinates', trade(s)), ('slide 3 to the left', (0, -5))):
    has(f'<premise>{name}</premise><response><m>{pr(q)}</m></response>')
assert flipx((-7, 2)) == (-7, -2) and flipy((-7, 2)) == (7, 2) and trade((-7, 2)) == (2, -7)

# rectangles' corners
def missing(ps): return ([x for x in {p[0] for p in ps} if sum(p[0] == x for p in ps) == 1][0], [y for y in {p[1] for p in ps} if sum(p[1] == y for p in ps) == 1][0])
assert missing([(-4, 3), (2, 3), (2, -1)]) == (-4, -1)
# the box example and the area problems
assert area(g.BOX) == 11 == 24 - 3 - 6 - 4 and all(pr(p) in T for p in g.BOX)
assert area(g.KITE) == 24 == Fr(6 * 8, 2) and all(pr(p) in T for p in g.KITE)
e = [sq(sub(g.KITE[i], g.KITE[(i + 1) % 4])) for i in range(4)]; assert e == [18, 18, 34, 34]
assert {(-2 - x, y) for x, y in g.KITE} == set(g.KITE)
P = [(-2, -1), (3, -1), (5, 2), (0, 2)]; assert area(P) == 15 == 21 - 6 and sub(P[0], P[3]) == sub(P[1], P[2]) == (2, 3) and sq((2, 3)) < 25
assert area(g.QUAD) == Fr(31, 2) and 3 + Fr(9, 2) + 4 + 3 == Fr(29, 2) and all(pr(p) in T for p in g.QUAD); has('30-14.5=15.5')
# octagon
O = [(1, 3), (3, 1), (3, -1), (1, -3), (-1, -3), (-3, -1), (-3, 1), (-1, 3)]
assert set(O) == {(a * x, b * y) for x, y in ((1, 3), (3, 1)) for a in (1, -1) for b in (1, -1)}
assert {sq(sub(O[i - 1], O[i])) for i in range(8)} == {4, 8}
for i in range(8):
    u, v = sub(O[i], O[i - 1]), sub(O[i], O[(i + 1) % 8]); assert abs(math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.sqrt(sq(u) * sq(v)))) - 135) < 1e-6
# distances
assert g.STEPS[1] - g.STEPS[0] == 7 and 5 - (-4) == 9 and 6 - 1 == 5 and -1 - (-6) == 5 and 1 - (-6) == 7; has('answer="9"')
assert 2 * ((5 + 3) + (4 + 2)) == 28 and 2 * (2 + 2) == 8 and 8 * 6 == 48; has('answer="28"')
# every square with corners (1,2) and (5,2)
A, B = (1, 2), (5, 2); R = range(-6, 12); found = set()
for c, d in combinations([(x, y) for x in R for y in R if (x, y) not in (A, B)], 2):
    D = sorted(sq(sub(p, q)) for p, q in combinations((A, B, c, d), 2))
    if D[0] == D[3] and D[4] == D[5] == 2 * D[0]: found.add(frozenset((c, d)))
assert found == {frozenset(x) for x in (((1, 6), (5, 6)), ((1, -2), (5, -2)), ((3, 4), (3, 0)))}
# rhombus question
Q = [(-2, 0), (0, 3), (2, 0), (0, -3)]; assert len({sq(sub(Q[i - 1], Q[i])) for i in range(4)}) == 1 and sub(Q[1], Q[0])[0] * sub(Q[1], Q[2])[0] + 9 != 0
# plane picture
assert g.POINTS == {'P': (3, 2), 'Q': (-4, 3), 'R': (-2, -3), 'S': (4, -2)} and g.TRADE == (5, 2) and g.SIGNS == (4, 3)
print('treasure-map: math ok')

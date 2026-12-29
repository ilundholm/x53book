"""Recomputes the Chapter 15 Boss Level by building the drilled cubes block by block, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch15 as g

T = (ROOT / 'source' / 'ch15' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


DIR = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
skin = lambda s: sum((x + i, y + j, z + k) not in s for x, y, z in s for i, j, k in DIR)
box = lambda a, b, c: set(product(range(a), range(b), range(c)))

# the drilled cube: really drill three square holes through a grid of cubes, at every size
def drilled(L):
    N = 3 ** L; s = box(N, N, N)
    for j in range(1, L + 1):
        w = N // 3 ** j; mid = lambda v: (v // w) % 3 == 1
        s = {p for p in s if sum(map(mid, p)) < 2}
    return s


V, A = [], []
for L in range(4):
    s = drilled(L); assert s == g.sponge(L); V.append(Fr(27 * len(s), 27 ** L)); A.append(Fr(9 * skin(s), 9 ** L))
assert V[:3] == [27, 20, Fr(400, 27)] and A[:3] == [54, 72, Fr(352, 3)] and len(drilled(2)) == 400
assert [round(float(v), 1) for v in V] == [27, 20, 14.8, 11.0] and [round(float(a), 1) for a in A] == [54, 72, 117.3, 222.8]
has('<cell>14.8</cell><cell>117.3</cell>', '<cell>11.0</cell><cell>222.8</cell>', r'160-42\tfrac23=117\tfrac13', r'48\times\tfrac89=42\tfrac23')
s1 = drilled(1); t1 = sum((x + i, y + j, z + k) in s1 for x, y, z in s1 for i, j, k in DIR) // 2
assert t1 == 24 and 20 * 6 - 48 == 72 and 54 - 6 + 24 == 72 and Fr(72, 9) * 20 == 160 and 48 * Fr(8, 9) == 42 + Fr(2, 3)
corners = {p for p in s1 if all(v != 1 for v in p)}; assert len(corners) == 8 and len(s1 - corners) == 12
assert all(sum((x + i, y + j, z + k) in corners for i, j, k in DIR) == 2 and sum((x + i, y + j, z + k) in s1 - corners for i, j, k in DIR) == 0 for x, y, z in s1 - corners)
a, hide = [Fr(54)], Fr(48)                                       # the rule "20 copies at a ninth, less what's hidden", carried on
for _ in range(12):
    a.append(a[-1] * Fr(20, 9) - hide); hide *= Fr(8, 9)
assert a[:4] == A and all(a[i + 1] > 2 * a[i] for i in range(3, 12)) and A[3] < 2 * A[2]      # "after the first few rounds"

# the middle cut: three rhombuses make a six-pointed star, and six smaller stars around it
def inside(q, p):
    c = False
    for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
        if (y1 > q[1]) != (y2 > q[1]) and q[0] < (x2 - x1) * (q[1] - y1) / (y2 - y1) + x1:
            c = not c
    return c


pts = [g.flat(p) for p in g.MIDDLE]; r = [math.hypot(*p) for p in pts]
assert max(r) - min(r) < 1e-9 and all(abs(math.dist(pts[i], pts[i - 1]) - r[0]) < 1e-9 for i in range(6))            # a regular hexagon
big = g.star((0, 0), 1 / g.R6); small = [g.star(g.flat(tuple((v + .5) / 3 for v in p)), 1 / g.R6 / 3) for p in g.SMALL]; assert len(small) == 6
e = lambda v, i: int((v * 3 ** (i + 1)) % 3)
for i in range(161):
    for j in range(161):
        u, w = -.8 + .01 * i + .00137, -.8 + .01 * j + .00171
        p = [.5 - u / g.R2 - w / g.R6, .5 + u / g.R2 - w / g.R6, .5 + 2 * w / g.R6]
        assert abs(sum(p) - 1.5) < 1e-9
        if min(p) < 0 or max(p) > 1:
            assert not inside((u, w), pts); continue
        assert inside((u, w), pts)
        gone = [sum(e(v, k) == 1 for v in p) >= 2 for k in (0, 1)]
        assert gone[0] == inside((u, w), big) and (gone[0] or gone[1]) == (inside((u, w), big) or any(inside((u, w), q) for q in small))
rh = [[g.flat(tuple(q)) for q in ([(lambda v: (v.insert(k, 1.5 - x - y), v)[1])([x, y]) for x, y in [(1 / 3, 1 / 3), (2 / 3, 1 / 3), (2 / 3, 2 / 3), (1 / 3, 2 / 3)]])] for k in range(3)]
assert all(abs(math.dist(q[i], q[i - 1]) - math.dist(q[0], q[1])) < 1e-9 for q in rh for i in range(4))              # each tunnel's cut is a rhombus

# Mixed Practice
O = g.Solid([(1, 1, 0), (-1, 1, 0), (-1, -1, 0), (1, -1, 0), (0, 0, 1), (0, 0, -1)], [[i, (i + 1) % 4, t] for i in range(4) for t in (4, 5)])
assert (len(O.F), len(O.V), len(O.E)) == (8, 6, 12); has('8 faces, 6 vertices and 12 edges; 5 cuts')
assert 6 * 10 * 2 == 120 and 10 * 14 - 16 == 124 == 60 + 24 + 40
P = g.HOUSE; ar = abs(sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(5))) / 2
assert ar == 52 and ar * 6 == 312 and math.hypot(4, 3) == 5 and 2 * 52 + 60 + 60 == 224; has('(a) 312 cubic feet; (b) 224 square feet')
assert Fr(4 * 9, 9) == 4 and Fr(40, 8) == 5 and Fr(14, 4) == Fr(7, 2) and Fr(14, 40) == Fr(35, 100) and Fr(7, 2) / 5 == Fr(7, 10)
assert Fr(5, 2) * 4 * 3 == 30 == 24 + 12 * Fr(1, 2)
cake = box(4, 4, 3); fr = [sum((x + i, y + j, z + k) not in cake for i, j, k in DIR if k >= 0) for x, y, z in cake]
assert [fr.count(k) for k in (3, 2, 1, 0)] == [4, 16, 20, 8] and sum(fr) == 64 == 16 + 48; has('4 pieces have 3, 16 have 2, 20 have 1, and 8 have none.')
ring = lambda q: [q + i for i in range(4)]; F = []               # the frame: outer and inner rings, front and back
of, inn, ob, ib = ring(0), ring(4), ring(8), ring(12)
for i in range(4):
    j = (i + 1) % 4; F += [[of[i], of[j], inn[j], inn[i]], [ob[i], ob[j], ib[j], ib[i]], [of[i], of[j], ob[j], ob[i]], [inn[i], inn[j], ib[j], ib[i]]]
E = {frozenset((f[i - 1], f[i])) for f in F for i in range(4)}
assert (len(E), len(F)) == (32, 16) and 16 - 32 + 16 == 0; has('16-32+16=0')
ringcut = {frozenset(x) for x in ((of[0], inn[0]), (inn[0], ib[0]), (ib[0], ob[0]), (ob[0], of[0]))}; seen = {0}     # cut around one arm: still one piece
while True:
    more = {i for i, f in enumerate(F) for k in seen if len(set(f) & set(F[k])) == 2 and frozenset(set(f) & set(F[k])) not in ringcut} - seen
    if not more: break
    seen |= more
assert ringcut <= E and len(seen) == 16
# Praxis
assert (6 + 18) // 2 == 12 and 4 * 4 * 5 == 80 and 8 * 5 == 40 and 40 + 2 * 16 == 72 and 64 * 5 == 320
assert 6 * 4 * 3 == 72 and Fr(3, 2) * Fr(3, 4) == Fr(9, 8) and Fr(9, 8) * 64 == 72 and Fr(9, 8) * 4 == Fr(9, 2) and Fr(9, 8) * 16 == 18
assert 52 * 9 == 468 and 24 * 27 == 648 and 52 * 3 == 156 and 24 * 9 == 216
b = box(5, 4, 3); n = b - {(0, 0, z) for z in range(3)}; assert len(b) - len(n) == 3 and skin(b) - skin(n) == 2 and skin({(0, 0, z) for z in range(3)}) == 14
# stars on the middle cut: one for each surviving small cube whose center is on the plane
def alive(p, n):
    for _ in range(n):
        if sum(c % 3 == 1 for c in p) > 1: return False
        p = tuple(c // 3 for c in p)
    return True


stars = [sum(2 * sum(p) + 3 == 3 * 3 ** n and alive(p, n) for p in product(range(3 ** n), repeat=3)) for n in range(3)]
assert stars == [1, 6, 6 * 6 + 6]; has('six of the small drilled cubes', 'each of those six of its own, and puts one more near the middle of each side of the hexagon')

print('boss-15: math ok')

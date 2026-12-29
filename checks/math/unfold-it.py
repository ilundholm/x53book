"""Recomputes the nets, counts and areas in Section 15.1, and checks that key values still appear in the source."""
import math, sys
from collections import deque
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch15 as g

T = (ROOT / 'source' / 'ch15' / 'unfold-it.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# ---------------- cube nets, by rolling a cube over the squares and noting which face touches down
STEP = {'E': (1, 0), 'W': (-1, 0), 'N': (0, 1), 'S': (0, -1)}


def roll(c, d):                                                  # c = (bottom, east, north, west, south, top)
    b, e, n, w, s, t = c
    return {'E': (e, t, n, b, s, w), 'W': (w, b, n, t, s, e), 'N': (n, e, t, w, b, s), 'S': (s, e, b, w, t, n)}[d]


def land(cells, order='ENWS'):
    cells = set(cells); a = min(cells); st = {a: (0, 1, 2, 3, 4, 5)}; q = deque([a])
    while q:
        p = q.popleft()
        for k in order:
            b = (p[0] + STEP[k][0], p[1] + STEP[k][1])
            if b in cells and b not in st:
                st[b] = roll(st[p], k); q.append(b)
    assert len(st) == len(cells)
    return {p: c[0] for p, c in st.items()}


net = lambda c: len(set(land(c).values())) == 6
norm = lambda c: tuple(sorted((x - min(p[0] for p in c), y - min(p[1] for p in c)) for x, y in c))


def canon(c):
    out = []
    for f in (0, 1):
        d = [(-x, y) for x, y in c] if f else list(c)
        for _ in range(4):
            d = [(-y, x) for x, y in d]; out.append(norm(d))
    return min(out)


H = {((0, 0),)}
for _ in range(5):
    H = {canon(c + ((p[0] + dx, p[1] + dy),)) for c in H for p in c for dx, dy in STEP.values() if (p[0] + dx, p[1] + dy) not in c}
N = {c for c in H if net(c)}
assert len(H) == 35 and len(N) == 11 and len(H - N) == 24; has('exactly 35 ways', 'exactly 11 different nets', 'other 24 shapes')
row5 = lambda c: any(all((x + i, y) in c for i in range(5)) or all((x, y + i) in c for i in range(5)) for x, y in c)
block = lambda c: any({(x + 1, y), (x, y + 1), (x + 1, y + 1)} <= set(c) for x, y in c)
assert not any(row5(c) or block(c) for c in N)
for c in H:                                                      # a 2 by 2 block always wastes a square, wherever the slit goes
    if block(c):
        assert all(len(set(land(c, o).values())) < 6 for o in ('ENWS', 'NESW', 'WSEN', 'SWNE'))
outline = lambda c: sum((x + dx, y + dy) not in c for x, y in c for dx, dy in STEP.values())
assert {outline(c) for c in N} == {14} and {sum(((x + 1, y) in c) + ((x, y + 1) in c) for x, y in c) for c in N} == {5}; has('14 inches', '24-10=14')
assert {k: net(v) for k, v in g.HEXES.items()} == {'A': False, 'B': True, 'C': False, 'D': False}
OPP = {0: 5, 5: 0, 1: 3, 3: 1, 2: 4, 4: 2}
L = land([d[:2] for d in g.DIE]); nm = {L[d[:2]]: d[2] for d in g.DIE}; assert len(nm) == 6
assert {nm[f]: nm[OPP[f]] for f in nm} == {'P': 'S', 'S': 'P', 'R': 'T', 'T': 'R', 'Q': 'U', 'U': 'Q'}
has('Yes. R and T face each other, Q and U face each other, and that leaves P and S.')
R4 = [(i, 0) for i in range(4)]
assert not net([(i, j) for i in range(3) for j in range(2)]) and not net([(i, 0) for i in range(6)])
assert not net(R4 + [(0, 1), (3, 1)]) and net(R4 + [(0, 1), (2, -1)]) and all(net(R4 + [(i, 1), (j, -1)]) for i in range(4) for j in range(4))

# ---------------- Euler: every convex solid we mention, with its cuts and folds
count = lambda S: (len(S.V), len(S.E), len(S.F))
for S, w in [(g.CUBE, (8, 12, 6)), (g.RAMP, (6, 9, 5)), (g.SQPYR, (5, 8, 5)), (g.PENTPR, (10, 15, 7)), (g.TETRA, (4, 6, 4)),
             (g.prism(g.ngon(6, 1), 1), (12, 18, 8)), (g.pyramid(g.ngon(5, 1), (0, 0, 1)), (6, 10, 6)), (g.pyramid(g.ngon(7, 1), (0, 0, 1)), (8, 14, 8)),
             (g.prism(g.ngon(7, 1), 1), (14, 21, 9)), (g.prism(g.ngon(20, 1), 1), (40, 60, 22))]:
    assert count(S) == w and w[0] - w[1] + w[2] == 2
has('Box: 8, 12, 6. Triangular prism: 6, 9, 5. Square pyramid: 5, 8, 5. Pentagonal prism: 10, 15, 7.', '(5, 5, 8)', '(8, 12, 18)', '(5, 6, 9)', '(6, 6, 10)', '22 faces, 40 vertices and 60 edges', 'answer="14"', 'answer="5"')
fold = {tuple(sorted(set(g.CUBE.F[a]) & set(g.CUBE.F[b]))) for a, b in g.CROSS}
assert len(fold) == 5 and len(set(g.CUBE.E) - fold) == 7
def parts(cuts, k=8):                                            # how many separate parts a network of cuts has (every corner counts)
    p = list(range(k))
    def top(i):
        while p[i] != i: i = p[i]
        return i
    for a, b in cuts: p[top(a)] = top(b)
    return len({top(i) for i in range(k)})


def pieces(S, cuts):                                             # how many pieces of paper are left if the other edges stay folded
    joined = [[i for i, f in enumerate(S.F) if set(e) <= set(f)] for e in S.E if e not in cuts]
    return parts(joined, len(S.F))


cut = g.BAND_CUTS; up = [(i, i + 4) for i in range(4)]
assert len(set(cut)) == 6 and set(cut) <= set(g.CUBE.E) and {i for e in cut for i in e} == set(range(8)) and parts(cut) == 2 and pieces(g.CUBE, cut) == 1
assert [e for e in g.CUBE.E if parts(cut + [e]) == 1 and e not in cut] == up         # only an upright edge joins the two parts
from itertools import combinations
for e in up: assert pieces(g.CUBE, cut + [e]) == 1
# every way to cut a cube so it stays in one piece and the cuts reach every corner in one connected network: always exactly 7 cuts
assert {k for k in range(13) for c in combinations(g.CUBE.E, k) if parts(c) == 1 and pieces(g.CUBE, c) == 1} == {7}
ln = lambda p, q: round(math.dist(p, q), 9)
assert all(ln(q[i], q[i - 1]) == 1 for q, _ in g.band_open() for i in range(4)) and all(ln(q[0], q[2]) == round(math.sqrt(2), 9) for q, _ in g.band_open())
has('three around the top and three around the bottom', "it's number 7", '7 cuts, 5 folds', '7+5=12')
E = (12 * 5 + 20 * 6) // 2; assert E == 90 and 2 + E - 32 == 60; has('90 seams and 60 corners')


# ---------------- nets unfold to the right areas, with no overlaps (sampled), and fold lines where they should be
def area(p):
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2


def inside(q, p):
    s = [(p[i][0] - p[i - 1][0]) * (q[1] - p[i - 1][1]) - (p[i][1] - p[i - 1][1]) * (q[0] - p[i - 1][0]) for i in range(len(p))]
    return all(v > 1e-9 for v in s) or all(v < -1e-9 for v in s)


def flat_ok(net, want):
    P = list(net.values()); assert abs(sum(map(area, P)) - want) < 1e-6, sum(map(area, P))
    X = [p[0] for q in P for p in q]; Y = [p[1] for q in P for p in q]
    for i in range(120):
        for j in range(120):
            assert sum(inside((min(X) + (max(X) - min(X)) * (i + .37) / 120, min(Y) + (max(Y) - min(Y)) * (j + .53) / 120), p) for p in P) <= 1
    assert len(g.shared(P)[0]) == len(P) - 1


flat_ok(g.unfold(g.RAMP, 3, g.RAMP_TREE), 84); assert 24 + 30 + 18 == 72 and 72 + 2 * Fr(4 * 3, 2) == 84 and (4 + 5 + 3) * 6 == 72 and 3 ** 2 + 4 ** 2 == 5 ** 2
flat_ok(g.unfold(g.SQPYR, 0, [(0, i) for i in range(1, 5)]), 96); assert 36 + 4 * Fr(6 * 5, 2) == 96 and 5 ** 2 - 3 ** 2 == 4 ** 2
flat_ok(g.unfold(g.CUBE, 1, g.CROSS), 6)
has('72+12=84', '96 square inches')
r, h = Fr(3, 2), 4; assert 2 * r == 3 and 2 * r * h == 12 and 2 * r * r == Fr(9, 2) and 12 + Fr(9, 2) == Fr(33, 2)
assert round(12 * math.pi, 1) == 37.7 and round(16.5 * math.pi, 1) == 51.8; has(r'16.5\pi', '37.7', '51.8', r'2.25\pi')
assert 2 * 5 * 12 + 25 == 145 and round(145 * math.pi, 1) == 455.5; has(r'145\pi', '455.5')
assert 2 * (2 + 3 + 6) == 22 and 2 * (6 + 14 + 21) == 82 and 2 * (5 + 12 + 13) == 60 and 10 * (5 + 12 + 13) + 2 * Fr(5 * 12, 2) == 360 and 300 + 2 * 60 == 420
has('answer="82"', 'answer="360"', '2(2+3+6)=22'); assert round(6 * math.pi, 1) == 18.8; has('18.8')

# ---------------- four equilateral triangles: exactly three shapes; roll a tetrahedron over them
K = lambda p: (round(p[0], 4), round(p[1], 4))


def grow(tris):
    for t in tris:
        for i in range(3):
            a, b, c = t[i], t[i - 1], t[i - 2]; m = (a[0] + b[0] - c[0], a[1] + b[1] - c[1])
            if not any({K(m), K(a), K(b)} == {K(v) for v in s} for s in tris):
                yield tris + [[m, a, b]]


def shape(tris):                                                 # distances between centers and corners don't change when a shape moves
    pts = sorted({K(v) for t in tris for v in t}); return tuple(sorted(round(math.dist(p, q), 3) for i, p in enumerate(pts) for q in pts[:i])) + (len(pts),)


def tetra(tris):
    lab = {0: dict(zip(map(K, tris[0]), 'abc'))}; q = [0]
    while q:
        i = q.pop()
        for j, t in enumerate(tris):
            s = set(map(K, t)) & set(lab[i])
            if j not in lab and len(s) == 2:
                lab[j] = {p: lab[i][p] for p in s}; new = next(p for p in map(K, t) if p not in s)
                lab[j][new] = (set('abcd') - set(lab[i].values())).pop(); q.append(j)
    return len({frozenset(v.values()) for v in lab.values()}) == 4


one = [[(0, 0), (1, 0), (.5, g.H3)]]; three = [c for a in grow(one) for c in grow(a)]; four = [c for a in three for c in grow(a)]
assert len({shape(c) for c in three}) == 1 and len({shape(c) for c in four}) == 3
assert {k: tetra([[tuple(p) for p in t] for t in v]) for k, v in g.TETRIAMONDS.items()} == {'P': True, 'Q': True, 'R': False}
assert len({shape(v) for v in g.TETRIAMONDS.values()}) == 3
spots = [shape(c) for c in grow(three[0])]; assert sorted(spots.count(shape(g.TETRIAMONDS[k])) for k in 'PQR') == [1, 2, 2] and spots.count(shape(g.TETRIAMONDS['P'])) == 1
has('P and Q work.')
print('unfold-it: math ok')

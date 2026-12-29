"""Recomputes the areas, shapes, slices and claims in Section 12.6, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12b as g

T = (ROOT / 'source' / 'ch12' / 'take-it-apart.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(Fr(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))), 2))


def sides(p):
    return sorted((p[i][0] - p[i - 1][0]) ** 2 + (p[i][1] - p[i - 1][1]) ** 2 for i in range(len(p)))


def inside(q, p):
    s = [(p[i][0] - p[i - 1][0]) * (q[1] - p[i - 1][1]) - (p[i][1] - p[i - 1][1]) * (q[0] - p[i - 1][0]) for i in range(len(p))]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


# the tangram: areas, and an exact cover of the 4 by 4 square (sample points off every edge)
t = g.TANGRAM
fr = {k: area(p) / 16 for k, p in t.items()}
assert fr == {'A': Fr(1, 4), 'B': Fr(1, 4), 'C': Fr(1, 8), 'D': Fr(1, 16), 'E': Fr(1, 8), 'F': Fr(1, 16), 'G': Fr(1, 8)} and sum(fr.values()) == 1
for x, y in product(range(40), range(40)):
    q = (Fr(x, 10) + Fr(1, 37), Fr(y, 10) + Fr(1, 53)); assert sum(inside(q, p) for p in t.values()) == 1
u = area(t['D']); assert [area(t[k]) / u for k in 'ABCDEFG'] == [4, 4, 2, 1, 2, 1, 2]; has(r'4+4+2+1+2+1+2=16')
assert sides(t['D']) == sides(t['F']) == [2, 2, 4] and sides(t['C']) == [4, 4, 8] and sides(t['E']) == [2] * 4 and sides(t['G']) == [2, 2, 4, 4] and sides(t['A']) == [8, 8, 16]
assert fr['A'] + fr['C'] == Fr(3, 8) and fr['A'] + fr['B'] == Fr(1, 2); has('answer="3"', 'answer="8"')
# perimeters, short side a and long side c of the small triangle: square 4a; the others 2a + 2c
per = lambda p: sum(math.sqrt(v) for v in sides(p))
assert per(t['E']) < per(t['C']) and abs(per(t['C']) - per(t['G'])) < 1e-9
# only the parallelogram has no fold line
def folds(p):
    c = (sum(x for x, _ in p) / len(p), sum(y for _, y in p) / len(p)); q = [(x - c[0], y - c[1]) for x, y in p]
    near = lambda A, B: all(any(math.dist(a, b) < 1e-6 for b in B) for a in A)
    return sum(near([g.flip(v, a / 2) for v in q], q) for a in range(360))
assert {k: folds(p) for k, p in t.items()} == {'A': 1, 'B': 1, 'C': 1, 'D': 1, 'E': 4, 'F': 1, 'G': 0}
assert folds([(0, 0), (5, 0), (5, 2), (0, 2)]) == 2 and folds([(0, 0), (7, 0), (65 / 14, math.sqrt(25 - (65 / 14) ** 2))]) == 0
# chunks
for k, (a, b) in g.CHUNKS.items(): assert area(a) == area(b) == 8 and sides(a) == sides(b) == [16, 16, 32]
P = {'square': 4 * 4, 'triangle': 8 + 2 * math.sqrt(32), 'parallelogram': 2 * 4 + 2 * math.sqrt(32)}; assert P['square'] < P['triangle'] == P['parallelogram']
# three pieces: exact shapes from one medium and two small (short side of a small one is 1; medium has sides r, r, 2)
S = Fr(1, 2)
for shape, parts in (([(0, 0), (2, 0), (2, 1), (0, 1)], [[(0, 0), (2, 0), (1, 1)], [(0, 0), (1, 1), (0, 1)], [(2, 0), (2, 1), (1, 1)]]),
                     ([(0, 0), (3, 0), (2, 1), (1, 1)], [[(0, 0), (2, 0), (1, 1)], [(2, 0), (2, 1), (1, 1)], [(2, 0), (3, 0), (2, 1)]]),
                     ([(0, 0), (2, 0), (0, 2)], [[(0, 0), (1, 1), (0, 2)], [(0, 0), (1, 0), (1, 1)], [(1, 0), (2, 0), (1, 1)]])):
    assert area(shape) == 2 == sum(map(area, parts)) and [area(p) for p in parts] == [1, S, S]
    for x, y in product(range(-2, 33), range(-2, 23)):
        q = (Fr(x, 10) + Fr(1, 37), Fr(y, 10) + Fr(1, 53)); assert sum(inside(q, p) for p in parts) == inside(q, shape)
# two 3-4-5 triangles: all six ways to put matching sides together
def join(k, flip):
    T0 = [(0, 0), (4, 0), (0, 3)]; a, b = [((0, 0), (4, 0)), ((0, 0), (0, 3)), ((4, 0), (0, 3))][k]; c = [v for v in T0 if v not in (a, b)][0]
    d = (b[0] - a[0], b[1] - a[1]); n = d[0] ** 2 + d[1] ** 2; s = Fr((c[0] - a[0]) * d[0] + (c[1] - a[1]) * d[1], n); h = Fr((c[1] - a[1]) * d[0] - (c[0] - a[0]) * d[1], n)
    s2 = s if flip else 1 - s; e = (a[0] + s2 * d[0] + h * d[1], a[1] + s2 * d[1] - h * d[0]); return [a, c, b, e]
kinds = set()
for k, fl in product(range(3), (0, 1)):
    q = join(k, fl); e = [(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]) for i in range(4)]; L = [x * x + y * y for x, y in e]
    cr = [e[i - 1][0] * e[i][1] - e[i - 1][1] * e[i][0] for i in range(4)]; dt = [e[i - 1][0] * e[i][0] + e[i - 1][1] * e[i][1] for i in range(4)]
    if 0 in cr: kinds.add('isosceles triangle')
    elif all(v == 0 for v in dt): kinds.add('rectangle'); assert len(set(L)) == 2
    elif L[0] == L[2] and L[1] == L[3]: kinds.add('leaning parallelogram')
    elif L[0] == L[1] or L[1] == L[2]: kinds.add('kite')
assert kinds == {'isosceles triangle', 'rectangle', 'leaning parallelogram', 'kite'}

# slices of a cube: each picture is flat, has its corners on edges of the cube, and is the shape it says
sub = lambda a, b: tuple(x - y for x, y in zip(a, b)); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
for k, q in g.SLICES.items():
    nrm = cross(sub(q[1], q[0]), sub(q[2], q[0])); assert all(abs(dot(nrm, sub(p, q[0]))) < 1e-9 for p in q)
    assert all(sum(c in (0, 1) for c in p) >= 2 for p in q)
    e = [sub(q[i], q[i - 1]) for i in range(len(q))]; L = [round(dot(v, v), 9) for v in e]; D = [round(dot(e[i - 1], e[i]), 9) for i in range(len(e))]
    assert len(q) == {'square': 4, 'rectangle': 4, 'triangle': 3, 'hexagon': 6}[k]
    if k in ('square', 'rectangle'): assert set(D) == {0} and (len(set(L)) == 1) == (k == 'square')
    if k == 'hexagon': assert set(L) == {.5} and set(D) == {.25} and all(list(p).count(.5) == 1 for p in q)   # equal sides, 60 degree turns, midpoints
# the first cut in the slicing game: straight down through a diagonal of the top, as tall as the cube, as long as the diagonal; each half is a triangular prism
q = g.SLICES['rectangle']; assert {p[:2] for p in q} == {(1, 0), (0, 1)} and {p[2] for p in q} == {0, 1} and sorted({round(dot(v, v), 9) for v in (sub(q[i], q[i - 1]) for i in range(4))}) == [1, 2]
side = lambda p: p[0] + p[1] - 1
half = [p for p in product((0, 1), repeat=3) if side(p) <= 0]; assert len(half) == 6 and sorted(p[2] for p in half) == [0, 0, 0, 1, 1, 1]
has('at most one straight line on each face', 'And 6 is the most.', 'The face is a rectangle, but not a square')
# most sides of a slice: try thousands of planes on a cube and on a square pyramid
def most(verts, edges):
    import random; r = random.Random(2); best = 0
    for _ in range(20000):
        v = [r.gauss(0, 1) for _ in range(3)]; w = [r.random() for _ in verts]; c = [sum(a * p[i] for a, p in zip(w, verts)) / sum(w) for i in range(3)]
        s = [dot(v, sub(p, c)) for p in verts]; best = max(best, sum(s[a] * s[b] < 0 for a, b in edges))
    return best
cube = list(product((0, 1), repeat=3)); ce = [(i, j) for i, j in combinations(range(8), 2) if sum(a != b for a, b in zip(cube[i], cube[j])) == 1]
assert most(cube, ce) == 6 and most([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (.5, .5, 1)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]) == 5
# snipped cube, stack, cubes
assert 8 + 6 == 14 and 8 * 3 == 24 and 24 - (24 * 3 // 2) + 14 == 2; has('14 faces: 8 triangles and 6 octagons. It has 24 corners.')
H = g.STACK; n = sum(map(sum, H)); assert n == 8 and 3 * 2 * 3 - n == 10; has('10 more')
full = {(x, 1 - r, z) for r in range(2) for x in range(3) for z in range(H[r][x])}
unseen = [c for c in full if (c[0] - 1, c[1], c[2]) in full and (c[0], c[1] - 1, c[2]) in full and (c[0], c[1], c[2] + 1) in full]; assert unseen == [(1, 1, 0)] and (2, 1, 0) in full
assert 3 ** 3 == 27 and 27 - 1 == 26 and 6 * 9 == 54; has('answer="27"')
# hexagon
assert Fr(1, 6) + Fr(1, 3) + Fr(1, 2) == 1 and Fr(1, 4) * Fr(1, 4) == Fr(1, 16)
# four little Ls cover the big one, and each has sides half as long
assert area(g.ELL3) == 3 and [sides(p) for p in g.ELL_CUT] == [[v / 4 for v in sides(g.ELL3)]] * 4
def cellset(p):
    def pin(q):
        t = False
        for i in range(len(p)):
            a, b = p[i - 1], p[i]
            if (a[1] > q[1]) != (b[1] > q[1]) and q[0] < (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1]) + a[0]: t = not t
        return t
    return {(a, b) for a in range(4) for b in range(4) if pin((a / 2 + .25, b / 2 + .25))}
C = [cellset(p) for p in g.ELL_CUT]; assert all(len(c) == 3 for c in C) and set().union(*C) == cellset(g.ELL3) and sum(map(len, C)) == 12
# the boat can't be built without flipping the parallelogram, however you place the other six (every tiling is tried). Shapes are read from the widget.
from shapely.geometry import Polygon
from shapely.ops import unary_union
import re
W = (ROOT / 'assets' / 'widgets' / 'take-it-apart.html').read_text(encoding='utf-8'); r = math.sqrt(2)
G_ = float(re.search(r'\bG = ([\d.]+)', W).group(1))
boat = eval(re.search(r"name: 'Boat', put: (\[.*\]) \}", W).group(1), {'G': G_, 'r': r})
SH = {'L': [(0, 0), (2, 0), (0, 2)], 'M': [(0, 0), (r, 0), (0, r)], 'S': [(0, 0), (1, 0), (0, 1)], 'Q': [(0, 0), (1, 0), (1, 1), (0, 1)], 'P': [(0, 0), (1, 0), (2, 1), (1, 1)]}
def tidy(R):
    R = R.buffer(-1e-3, join_style=2).buffer(1e-3, join_style=2)
    return [x.simplify(1e-4) for x in getattr(R, 'geoms', [R]) if x.area > 1e-5]
def sharpest(R):                                      # a corner of the uncovered part, and the way its next side goes (inside on the left)
    c = list(R.exterior.coords)[:-1]; c = c if R.exterior.is_ccw else c[::-1]; hd = lambda a, b: math.atan2(b[1] - a[1], b[0] - a[0])
    return min((math.degrees(hd(c[i], c[i - 1]) - hd(c[i], c[(i + 1) % len(c)])) % 360, c[i], hd(c[i], c[(i + 1) % len(c)])) for i in range(len(c)))[1:]
def fills(R, left, flip):                             # can the pieces in left fill R? some piece must have a corner at R's sharpest corner
    if not R: return not left
    R = sorted(R, key=lambda x: x.area)
    if R[0].area < .49: return False
    b, th = sharpest(R[0])
    for k in dict.fromkeys(left):
        p = [(-x, y) if flip and k == 'P' else (x, y) for x, y in SH[k]]; p = p if Polygon(p).exterior.is_ccw else p[::-1]
        for i in range(len(p)):
            q = p[(i + 1) % len(p)]; a = th - math.atan2(q[1] - p[i][1], q[0] - p[i][0]); c, s = math.cos(a), math.sin(a)
            w = Polygon([(b[0] + (x - p[i][0]) * c - (y - p[i][1]) * s, b[1] + (x - p[i][0]) * s + (y - p[i][1]) * c) for x, y in p])
            if w.difference(R[0]).area < 1e-3:
                l = list(left); l.remove(k)
                if fills(tidy(R[0].difference(w)) + R[1:], l, flip): return True
    return False
R = tidy(unary_union([Polygon(q[1:]).buffer(1e-7, join_style=2) for q in boat])); assert abs(sum(x.area for x in R) - 8) < 1e-3
assert fills(R, list('LLMSSQP'), True) and not fills(R, list('LLMSSQP'), False); has('The parallelogram has to be flipped to fit the boat')
print('take-it-apart: math ok')

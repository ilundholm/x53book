"""Recomputes the trays, lengths, areas and answers in Section 14.5, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14b as g

T = (ROOT / 'source' / 'ch14' / 'squares-on-a-triangle.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(Fr(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))))) / 2


def sq(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2                    # squared length, exact
def dot(v, p, q): return (p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])
def square(p): return len({sq(p[i - 1], p[i]) for i in range(4)}) == 1 and all(dot(p[i], p[i - 1], p[(i + 1) % 4]) == 0 for i in range(4))


def inside(q, p):
    s = [(p[i][0] - p[i - 1][0]) * (q[1] - p[i - 1][1]) - (p[i][1] - p[i - 1][1]) * (q[0] - p[i - 1][0]) for i in range(len(p))]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


# the two trays: an exact cover by four right triangles and one or two squares, and the triangles only slide
for a, b in ((3, 4), (2, 5), (1, 6), (5, 12)):
    t1, g1 = g.tray(a, b, False); t2, g2 = g.tray(a, b, True); s = a + b
    assert len(g1) == 1 and len(g2) == 2 and all(square(q) for q in g1 + g2) and area(g1[0]) == a * a + b * b and sorted(map(area, g2)) == [a * a, b * b]
    for p, q in zip(t1, t2):
        assert len({(u[0] - v[0], u[1] - v[1]) for u, v in zip(p, q)}) == 1 and sorted(sq(p[i - 1], p[i]) for i in range(3)) == [a * a, b * b, a * a + b * b]
    for tr, gp in ((t1, g1), (t2, g2)):
        for x, y in product(range(6 * s), range(6 * s)):
            q = (Fr(x, 6) + Fr(1, 37), Fr(y, 6) + Fr(1, 53)); assert sum(inside(q, p) for p in tr + gp) == 1
    assert s * s - 4 * Fr(a * b, 2) == a * a + b * b
assert (g.A_, g.B_) == (3, 4)

# every way to slide the triangles on the grid: which leave one square, or two? (this is what the interactive has to recognize)
def brute(a, b, N=7, K=4):
    pts = [(Fr(i, K) + Fr(1, 37), Fr(j, K) + Fr(1, 53)) for i in range(N * K) for j in range(N * K)]
    mask = lambda f: sum(1 << k for k, q in enumerate(pts) if f(q))
    shapes = [[(0, 0), (a, 0), (0, b)], [(b, 0), (b, a), (0, 0)], [(a, b), (0, b), (a, 0)], [(0, a), (0, 0), (b, a)]]
    M = []
    for i, sh in enumerate(shapes):
        w, h = (b, a) if i % 2 else (a, b)
        M.append({(x, y): mask(lambda q: inside(q, [(u + x, v + y) for u, v in sh])) for x in range(N - w + 1) for y in range(N - h + 1)})
    full = (1 << len(pts)) - 1
    box = {(x, y, s): mask(lambda q: x < q[0] < x + s and y < q[1] < y + s) for s in range(1, N) for x in range(N - s + 1) for y in range(N - s + 1)}
    tilt = mask(lambda q: inside(q, g.tray(a, b, False)[1][0]))
    vals = {}
    for k1, m1 in box.items():
        for k2, m2 in box.items():
            if k1 < k2 and not m1 & m2 and k1[2] ** 2 + k2[2] ** 2 == a * a + b * b: vals[m1 | m2] = 2
    vals[tilt] = 1
    return {(p0, p1, p2, p3): vals[full ^ (m0 | m1 | m2 | m3)] for p0, m0 in M[0].items() for p2, m2 in M[2].items() if not m0 & m2
            for p1, m1 in M[1].items() if not (m0 | m2) & m1 for p3, m3 in M[3].items() if not (m0 | m1 | m2) & m3 and full ^ (m0 | m1 | m2 | m3) in vals}
def widget_two(a, b, pos, N=7):
    if pos[0] != pos[2] or pos[1] != pos[3]: return False
    R = [(*pos[0], a, b), (*pos[1], b, a)]; free = lambda P, Q: P[0] + P[2] <= Q[0] or Q[0] + Q[2] <= P[0] or P[1] + P[3] <= Q[1] or Q[1] + Q[3] <= P[1]
    C = lambda s: [(x, y, s, s) for x in (0, N - s) for y in (0, N - s)]
    return free(*R) and any(free(p, q) and all(free(r, p) and free(r, q) for r in R) for p in C(a) for q in C(b))
for a, b in ((3, 4), (2, 5), (1, 6)):
    found = brute(a, b); ones = [k for k, v in found.items() if v == 1]; twos = [k for k, v in found.items() if v == 2]
    assert ones == [((0, 0), (a, 0), (b, a), (0, b))], ones
    assert twos and all(widget_two(a, b, k) for k in twos), (a, b, [k for k in twos if not widget_two(a, b, k)])
assert 9 + 16 == 25 == 5 ** 2 and 4 + 25 == 29 and 1 + 36 == 37; has('9+16=25', '4+25=29', '1+36=37')

# the picture of three squares
R_, P_, Q_ = (0, 0), (3, 0), (0, 4)
for p, q, r, A in ((R_, P_, Q_, 9), (R_, Q_, P_, 16), (P_, Q_, R_, 25)):
    s = g.outward(p, q, r); assert square(s) and area(s) == A and not inside((Fr(1), Fr(1)), s)
# lawn and roots
w, h = g.LAWN; assert (w, h) == (80, 60) and w * w + h * h == 100 ** 2 and w + h - 100 == 40
assert 70 ** 2 + 40 ** 2 == 6500 and 80 ** 2 < 6500 < 81 ** 2 == 6561 and Fr(806, 10) ** 2 == Fr('6496.36') and Fr(807, 10) ** 2 == Fr('6512.49') and round(math.sqrt(6500), 1) == 80.6
assert 50 ** 2 - 30 ** 2 == 40 ** 2 and round(math.sqrt(3400)) == 58
for m in g.STAIRS + (1000,):
    z = g.zigzag(m, Fr(80), Fr(60)); assert z[-1] == (80, 60) and sum(abs(z[i][0] - z[i - 1][0]) + abs(z[i][1] - z[i - 1][1]) for i in range(1, len(z))) == 140 and len(z) == 2 * m + 1
    assert max(abs(60 * x - 80 * y) / 100 for x, y in z) == Fr(48, m)                                         # it does get close to the diagonal
assert sum(g.ROPE) == 12
(x1, y1), (x2, y2) = g.GRID; assert (x2 - x1, y2 - y1) == (7, 3) and 49 + 9 == 58 and Fr(76, 10) ** 2 == Fr('57.76') and abs(math.sqrt(58) - 7.6) < .05
has('P(-3, -1)', 'Q(4, 2)')
# check yourself
assert 81 + 1600 == 1681 == 41 ** 2 and 1681 / 2 == 840.5 and 17 ** 2 - 8 ** 2 == 225 == 15 ** 2 and abs(math.sqrt(289 + 64) - 18.8) < .06 and 81 < 9 + 81 < 100
assert 49 + 576 == 625 and 16 + 25 != 36 and 400 + 441 == 841 == 29 ** 2 and 25 + 25 == 50 != 49
assert [n for n in range(1, 1000) if n * n + (n + 1) ** 2 == (n + 2) ** 2] == [3]
assert [sq((0, 0), (3, 4)), sq((1, 1), (3, 3)), sq((2, 3), (2, -4)), sq((-1, 0), (2, 1)), sq((-6, -2), (6, 3))] == [25, 8, 49, 10, 169]
# practice
r1 = lambda x: round(x, 1)
assert 25 + 144 == 169 and r1(math.sqrt(52)) == 7.2 and 625 - 49 == 24 ** 2 and r1(math.sqrt(56)) == 7.5 and 81 - 25 == 56
a, b, e = g.CHAIN; assert a * a + b * b == 15 ** 2 and 15 ** 2 + e * e == 17 ** 2 and a + b + e + 17 == 46 and Fr(a * b + 15 * e, 2) == 114
A, B, D = (-2, -1), (4, -1), (1, 3); assert [sq(A, B), sq(A, D), sq(B, D)] == [36, 25, 25] and area([A, B, D]) == 12
q = g.TILTED; assert square(q) and area(q) == 10 and sq(q[0], q[1]) == 10 and sq(q[0], q[2]) == 20 == sq(q[1], q[3])
for p in q: has(f'<m>({p[0]},{p[1]})</m>')
assert 36 ** 2 + 77 ** 2 == 1296 + 5929 == 7225 == 85 ** 2 and 2 * 7225 - 86 ** 2 < 85 ** 2                    # parallelogram law: the other diagonal is shorter
five = [(x, y) for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y == 25]; assert len(five) == 12
assert r1(math.sqrt(136)) == 11.7 and 100 - 36 == 64
for a, b in ((3, 4), (2, 5), (5, 12)):
    t1, t2, m = g.garfield(a, b); z = [t1[0], t2[1], t2[2], t1[2]]
    assert area(z) == Fr((a + b) ** 2, 2) == area(t1) + area(t2) + area(m) and area(m) == Fr(a * a + b * b, 2) and dot(m[1], m[0], m[2]) == 0
assert g.HALF == (3, 4) and 12 ** 2 + 12 ** 2 == 288 < 18 ** 2 == 324 < 24 ** 2 and r1(math.sqrt(288)) == 17.0
# praxis
tri = [(-3, -2), (5, -2), (5, 4)]; assert area(tri) == 24 and dot(tri[1], tri[0], tri[2]) == 0; has('answer="24"')
assert [p for p in ((7, 4), (2, -4), (2, 4), (5, -1)) if sq(p, (2, -1)) == 25] == [(2, 4)] and (1 - 4, -2 + 3) == (-3, 1)
print('squares-on-a-triangle: math ok')

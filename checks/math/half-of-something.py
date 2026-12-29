"""Recomputes the areas, heights and claims in Section 14.3, from the pictures' own coordinates where there's a picture, and checks that key values still appear."""
import math, sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14a as g

T = (ROOT / 'source' / 'ch14' / 'half-of-something.ptx').read_text(encoding='utf-8')
H2 = Fr(1, 2)


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(sum(Fr(p[i - 1][0]) * Fr(p[i][1]) - Fr(p[i][0]) * Fr(p[i - 1][1]) for i in range(len(p)))) / 2


def sides(p):
    return [math.dist(p[i], p[i - 1]) for i in range(len(p))]


def height(p, a, b, c):
    """distance from corner c to the line through a and b"""
    (x, y), (u, v), (s, t) = p[a], p[b], p[c]
    return abs((u - x) * (t - y) - (s - x) * (v - y)) / math.dist(p[a], p[b])


# play: any tip on the line, and all three bases; slices keep their lengths; a mile away
for i in range(-12, 33):
    t = [(0, 0), (5, 0), (Fr(i, 4), 4)]; assert area(t) == 10
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): assert abs(math.dist(t[a], t[b]) * height(t, a, b, c) - 20) < 1e-9
    for y in range(5): assert (5 + (t[2][0] - 5) * Fr(y, 4)) - t[2][0] * Fr(y, 4) == 5 * (1 - Fr(y, 4))
far = [(0, 0), (5, 0), (5280, 4)]; assert area(far) == 10 and sum(sides(far)) > 2 * 5280
# straw frames
A = []
for (dx, h), _ in g.FRAMES:
    assert abs(math.hypot(dx, h) - 5) < 1e-9; A.append(area([(0, 0), (7, 0), (Fr(str(7 + dx)), Fr(str(h))), (Fr(str(dx)), Fr(str(h)))]))
assert A == [35, 28, Fr('9.8')]
assert area(g.LEAN) == 28 == 7 * 4 and sorted(sides(g.LEAN)) == [5, 5, 7, 7] and area([(3, 0), (10, 0), (10, 4), (3, 4)]) == 28
# the box: any base, height and overhang
b, h, s = 3, 3, 4
assert area(g.STEEP) == b * h == (b + s) * h - s * h
for b in range(1, 8):
    for h in range(1, 8):
        for s in range(0, 20):
            assert area([(0, 0), (b, 0), (b + s, h), (s, h)]) == b * h == (b + s) * h - 2 * H2 * s * h
# the twin
P, Q, R = g.TWIN; D = (Q[0] + R[0] - P[0], Q[1] + R[1] - P[1]); assert area([P, Q, D, R]) == 2 * area(g.TWIN) and D == (9, 4)
m = ((Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2); assert (2 * m[0] - P[0], 2 * m[1] - P[1]) == D
# height outside
assert area(g.OUTSIDE) == 10 == H2 * 7 * 5 - H2 * 3 * 5 and H2 * 35 == 17 + H2 and H2 * 15 == 7 + H2; has(r'17\tfrac12-7\tfrac12=10')
# the trapezoid, both ways, and Ada's way; both limits
A_, B_, S_, R_ = g.TRAP
assert area(g.TRAP) == 30 == H2 * 12 * 5 == 6 * 5 and (area([A_, B_, S_]), area([A_, S_, R_])) == (20, 10) and S_[0] - R_[0] == 4 and B_[0] == 8
tr = lambda a, b, h: H2 * (a + b) * h
for a in range(1, 9):
    for b in range(1, 9):
        for x in range(-3, 6): assert area([(0, 0), (b, 0), (x + a, 5), (x, 5)]) == tr(a, b, 5) == H2 * a * 5 + H2 * b * 5
        assert tr(0, b, 7) == H2 * b * 7 and tr(b, b, 7) == b * 7
# doubling any trapezoid by a half turn gives a parallelogram with base a + b, whichever way it leans
for a in range(1, 6):
    for b in range(1, 6):
        for x in range(-6, 9):
            q = [(0, 0), (b, 0), (x + a, 5), (x, 5)]; s = (b + x + a, 5); w = [(s[0] - u, s[1] - v) for u, v in q]   # the half turn around the middle of the right side
            assert (w[1], w[2]) == (q[2], q[1])
            big = [(0, 0), w[3], w[0], (x, 5)]; assert w[3] == (a + b, 0) and w[0][0] - x == a + b and area(big) == 2 * area(q)
has(r'8+4=12', r'12\times 5=60', r'\tfrac12ah+\tfrac12bh')
# check yourself
x = (13 ** 2 - 15 ** 2 + 14 ** 2) / 28; assert abs(math.sqrt(13 ** 2 - x * x) - 12) < 1e-9
assert [H2 * 14 * 12, 14 * 12, H2 * 13 * 12, H2 * 15 * 12, H2 * 13 * 14, 13 + 14 + 15] == [84, 168, 78, 90, 91, 42]
assert [H2 * 8 * 6, 8 * 6, tr(8, 4, 6), H2 * 5 * 6, tr(9, 5, 6)] == [24, 48, 36, 15, 42]
assert H2 * 9 * 10 == 45 and 9 * 5 == 45 and Fr(45, 18) == Fr(5, 2)
# practice
assert H2 * Fr(9, 2) * Fr(8, 3) == 6 and Fr('3.5') * Fr('1.2') == Fr('4.2') and tr(7, 10, 4) == 34
assert {k: area(p) for k, p in g.READ.items()} == {'P': 6, 'Q': 6, 'R': 5} == {'P': H2 * 4 * 3, 'Q': H2 * 4 * 3, 'R': H2 * 5 * 2}
t = [(3, 0), (6, 1), (0, 3)]; assert area(t) == 6 and all(p[0] != q[0] and p[1] != q[1] for p, q in zip(t, t[1:] + t[:1]))
assert [area(q) for q in ([(3, 0), (6, 0), (6, 1)], [(6, 1), (6, 3), (0, 3)], [(0, 0), (3, 0), (0, 3)])] == [Fr(3, 2), 6, Fr(9, 2)] and 18 - 12 == 6; has('<m>(3,0)</m>, <m>(6,1)</m> and <m>(0,3)</m>')
assert 10 + 12 > 15 and Fr(15, 10) == Fr(3, 2) and 15 * Fr(2, 3) == 10
for q in ((0, 7), (9, 3), (-4, 5)): assert area([(0, 0), (4, 0), q]) == area([(4, 0), (8, 0), q])
assert 10 * 5 == 50 and 5 <= 6
kite = [(0, 0), (4, -4), (14, 0), (4, 4)]; assert area(kite) == 56 == H2 * 14 * 8; has(r'2\times\tfrac12\times 14\times 4=56')
# straighten the fence: the bend slides parallel to the line joining the ends, and both parts keep their areas
W, H = g.FIELD; a, bend, top = [tuple(Fr(str(v)) for v in p) for p in g.BEND]; new = tuple(Fr(str(v)) for v in g.STRAIGHT[0])
assert g.STRAIGHT[1] == g.BEND[2] and new[1] == 0 and (new[0] - bend[0]) * (top[1] - a[1]) == (new[1] - bend[1]) * (top[0] - a[0])
assert area([(0, 0), a, bend, top, (0, H)]) == area([(0, 0), new, top, (0, H)]) == Fr(57, 2)
# praxis
assert 12 * Fr(11, 2) == 66 and 7 * Fr(11, 2) == 38 + H2 and 12 * 7 == 84
assert 80 + H2 * 10 * 3 == 95 and 80 + H2 * 10 * 11 == 135
assert [b for b in range(1, 40) if tr(7, b, 6) == 54] == [11] and 54 / 6 == 9
assert .5 * 6 * 8 * math.sin(math.radians(50)) < 24
print('half-of-something: math ok')

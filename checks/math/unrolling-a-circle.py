"""Recomputes the lengths, areas, answers and pictures in Section 14.4, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14b as g

T = (ROOT / 'source' / 'ch14' / 'unrolling-a-circle.ptx').read_text(encoding='utf-8')
pi = math.pi


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2


def per(p):
    return sum(math.dist(p[i - 1], p[i]) for i in range(len(p)))


near = lambda a, b, e=1e-9: abs(a - b) < e

# the wedges in the circle and in the row are congruent, and the row's flat part is a parallelogram that closes in on pi by 1
last = 0
for k in (4, 6, 8, 12, 16, 24, 48, 96):
    circ = g.circle_wedges(k); up, down = g.row_wedges(k)
    for w in circ + up + down:
        assert near(math.dist(w[0], w[1]), 1) and near(math.dist(w[0], w[2]), 1) and near(math.dist(w[1], w[2]), 2 * math.sin(pi / k))
    for i, (u, d) in enumerate(zip(up, down)):                       # neighbors share a whole side
        assert math.dist(u[0], d[1]) < 1e-9 and math.dist(u[2], d[0]) < 1e-9
        if i: assert math.dist(up[i][1], up[i - 1][2]) < 1e-9
    base, h = up[-1][2][0] - up[0][1][0], up[0][0][1]
    flat = sum(area(w) for w in circ)
    assert near(flat, base * h) and last < base < pi and h < 1 and flat < pi; last = base
    assert pi - flat < pi * (1 - h * h) + 1e-12                      # the bumps fit in the ring between radius h and radius 1
ring = lambda k: 1 - math.cos(pi / k)
assert ring(24) < 1 / 100 and 1 / 2000 < ring(96) * 1.1 and round(1 / ring(96), -2) == 1900 and near(ring(96), 1 / 2000, .00005)
has(r'With 24 wedges, the ring is less than <m>\tfrac1{100}</m>', r"about <m>\tfrac1{2000}</m>")
# pi is between 3 and 4: hexagon and square drawn from coordinates
H = [(math.cos(i * pi / 3), math.sin(i * pi / 3)) for i in range(6)]
assert near(per(H), 6) and near(per([(1, 1), (-1, 1), (-1, -1), (1, -1)]), 8) and 6 < 2 * pi < 8
# pizzas
b, s, c = g.BIG, g.SMALL, g.CRUST
assert (b, s, c) == (9, 6, 1) and b * b == 81 and 2 * s * s == 72 and round((81 - 72) * pi) == 28
assert (b - c) ** 2 == 64 and 2 * (s - c) ** 2 == 50 and 72 - 50 == 22 and 81 - 64 == 17 and 64 - 50 == 14 and 12 ** 2 == 4 * 6 ** 2
has(r'81\pi', r'72\pi', r'64\pi', r'50\pi', r'14\pi', r'22\pi', r'17\pi', 'about 28 square inches')
# tree
r = 100 / pi; assert round(r, 1) == 31.8 and round(pi * r * r, -1) == 3180 and round(pi * 31.8 ** 2, -1) == 3180 and round(100 * 31.8) == 3180
# lens
assert round(10 * pi) == 31 and round(25 * pi) == 79 and 10 * pi / 25 > 1 and 8 ** 2 == 4 * 4 ** 2
# check yourself
assert round(14 * 3.14, 2) == 43.96 and 2 * 7 == 14 and (10 / 2) ** 2 == 25 and 5 ** 2 == 25; has('43.96', 'answer="25"', 'answer="5"')
assert [3 ** 2, (4 / 2) ** 2, (8 / 2) ** 2, (12 / 2) ** 2, 5 ** 2] == [9, 4, 16, 36, 25]
# practice
r1 = lambda x: round(x, 1)
assert (r1(8 * pi), r1(16 * pi), r1(9 * pi), Fr(9, 2) ** 2, r1(20.25 * pi), r1(20 * pi), r1(100 * pi)) == (25.1, 50.3, 28.3, Fr(81, 4), 63.6, 62.8, 314.2)
w, h = g.WINDOW; assert (w, h) == (6, 7) and r1(w * h + pi * (w / 2) ** 2 / 2) == 56.1 and r1(2 * h + w + pi * w / 2) == 29.4 and (w / 2) ** 2 / 2 == 4.5; has('56.1', '29.4')
assert r1(26 * pi) == 81.7 and r1(63360 / (26 * pi)) == 775.7 and r1(63360 / (13 * pi)) == 1551.4 and 5280 * 12 == 63360
ins = sum((i + 1) ** 2 + (j + 1) ** 2 <= 25 for i in range(5) for j in range(5)); tou = sum(i * i + j * j < 25 for i in range(5) for j in range(5))
assert (ins, tou) == (15, 22) and (4 * ins, 4 * tou) == (60, 88) and 60 < 25 * pi < 88 and r1(25 * pi) == 78.5
assert Fr(49, 25) == Fr(196, 100) and r1(900 / (25 * pi)) == 11.5 and r1(1500 / (49 * pi)) == 9.7 and r1(49 * pi) == 153.9 and 2 * 9 == 18
for k in (1, 3, 10): assert near(k * k * pi * (6 / k / 2) ** 2, 9 * pi)
assert round(100 * pi / 4) == 79
D = {'A': (25.2, 8.0), 'B': (31.5, 10.1), 'C': (20.6, 6.5), 'D': (33.0, 9.4)}
for k, (a, d) in D.items(): has(f'<cell>{a}</cell><cell>{d}</cell>')
assert [round(a / d + 1e-9, 2) for a, d in D.values()] == [3.15, 3.12, 3.17, 3.51]
for r in (Fr(1), Fr(50), Fr(6371000)): assert 2 * (r + 2) - 2 * r == 4
assert r1(4 * pi) == 12.6
# praxis
assert (18 // 6) ** 2 == 9 == 324 // 36 and 324 // 6 == 54 and 12 * 5 == 60
assert 12 * 9 - 8 * 5 == 68 and (12 - 8) * (9 - 5) == 16 and 108 + 40 == 148 and (36 // 4 // 3) ** 2 == 9 and 81 // 3 == 27 and 4 * 3 == 12; has('answer="9"', '108-40=68')
# Biscuit's yard: 40 feet of fence bent into a circle
import math as _m
assert round(20 / _m.pi, 2) == 6.37 and round(400 / _m.pi, 1) == 127.3 == round(_m.pi * (20 / _m.pi) ** 2, 1); has('127.3 square feet')
print('unrolling-a-circle: math ok')

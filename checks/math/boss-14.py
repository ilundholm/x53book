"""Recomputes the moons, lengths, areas and answers on the Chapter 14 Boss Level page."""
import math, sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14b as g

T = (ROOT / 'source' / 'ch14' / 'boss-level.ptx').read_text(encoding='utf-8')
pi = math.pi


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p): return abs(Fr(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))))) / 2
def per(p): return sum(math.dist(p[i - 1], p[i]) for i in range(len(p)))
near = lambda a, b, e=1e-9: abs(a - b) < e
r1 = lambda x: round(x, 1)


# moons on a right triangle with the square corner at (0, 0), legs a and b, measured by counting points (no formula for a moon used)
def count(a, b, step=.02):
    k, R = (a / 2, b / 2), math.hypot(a, b) / 2
    L = B = tri = 0
    nx, ny = int((a + b) / step), int((a + b) / step)
    for i in range(nx):
        x = -b / 2 + (i + .5) * step
        for j in range(ny):
            y = -a / 2 + (j + .5) * step
            big = (x - k[0]) ** 2 + (y - k[1]) ** 2 < R * R
            if x < 0 and not big and x * x + (y - b / 2) ** 2 < b * b / 4: L += 1
            elif y < 0 and not big and (x - a / 2) ** 2 + y * y < a * a / 4: B += 1
            elif x > 0 and y > 0 and x / a + y / b < 1: tri += 1
    return [v * step * step for v in (L, B, tri)]
for a, b in ((8, 6), (5, 2), (4, 4)):
    L, B, t = count(a, b); assert near(L + B, a * b / 2, .06) and near(t, a * b / 2, .06), (a, b, L, B, t)
a, b = g.MOON; assert (a, b) == (8, 6) and a * a + b * b == 100
hc = lambda d: Fr(d, 2) ** 2 / 2                                                 # half circle, as a multiple of pi
assert (hc(8), hc(6), hc(10)) == (8, Fr(9, 2), Fr(25, 2)) and hc(8) + hc(6) == hc(10) and Fr(8 * 6, 2) == 24; has(r'24+8\pi+4.5\pi-12.5\pi')
for p in range(1, 30):
    for q in range(1, 30): assert hc(p) + hc(q) == Fr(p * p + q * q, 8)          # (c/2)^2/2 with c^2 = p^2 + q^2
# any point on the half circle makes a right angle
for d in range(1, 180):
    c = (math.cos(math.radians(d)), math.sin(math.radians(d))); assert near((c[0] + 1) * (c[0] - 1) + c[1] ** 2, 0)
assert 4 + 3 + 5 == 12 and r1(12 * pi) == 37.7 and 8 + 6 + 10 == 24 and round(pi / 2, 2) == 1.57
# on the map
k = (4, 3); assert all((x - 4) ** 2 + (y - 3) ** 2 == 25 for x, y in ((0, 0), (8, 0), (0, 6), (-1, 3), (4, -2))) and abs(-3 - -1) == 2 == abs(-4 - -2)
for p, q in ((3, 4), (5, 12), (8, 15), (2, 5)):                                   # both kinds of moons are equally fat
    assert near(p / 2 + q / 2 - math.hypot(p, q) / 2, q / 2 + p / 2 - math.hypot(p, q) / 2)
fat = [(p, 120 // p) for p in range(1, 11) if 120 % p == 0 and math.isqrt(p * p + (120 // p) ** 2) ** 2 == p * p + (120 // p) ** 2]
assert fat == [(8, 15)] and 64 + 225 == 17 ** 2 and 100 + 144 == 244; assert g.RECT == (15, 8)
# tables: seats around 6 joined squares
def seats(s): return sum((x + dx, y + dy) not in s for x, y in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
shapes = {frozenset([(0, 0)])}
for _ in range(5): shapes = {s | {(x + dx, y + dy)} for s in shapes for x, y in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + dx, y + dy) not in s}
S = {seats(s) for s in shapes}; assert (min(S), max(S)) == (10, 14) and seats({(i, 0) for i in range(6)}) == 14 and seats({(i, j) for i in range(3) for j in range(2)}) == 10
# mixed practice
p = g.TRAP; assert area(p) == 34 and per(p) == 26
for x, y in p: has(f'<m>({x},{y})</m>')
assert 4 * Fr(5 * 12, 2) == 120 and 25 + 144 == 169 and 4 * 13 == 52 and r1(120 / 13) == 9.2
w, h = g.FIELD; assert (w, h) == (80, 50) and r1(2 * w + pi * h) == 317.1 and int(w * h + pi * 625) == 5963 and 11 < (w * h + pi * 625) / 500 < 12
r = 30 / pi; assert round(r, 2) == 9.55 and r1(pi * r * r) == 286.5 and r1(900 / pi) == 286.5 and round(286.5 / 225, 2) == 1.27
assert r1(math.sqrt(75)) == 8.7 and r1(5 * math.sqrt(75)) == 43.3
s = [(0, 0), (12, 0), (12, 9), (4, 9), (0, 6)]; assert area(s) == 102 and per(s) == 40 and 2 * (12 + 9) == 42 and per([(0, 0), (12, 0), (12, 9), (4, 9), (4, 6), (0, 6)]) == 42
t = [(0, 0), (6, 2), (2, 5)]; assert area(t) == 13 and math.dist(t[1], t[2]) == 5 and Fr(26, 5) == Fr('5.2') and 6 * 5 - 6 - 6 - 5 == 13
for ri in (0, 1, 7, 1000): assert (ri * ri + 25) - ri * ri == 25
assert r1(25 * pi) == 78.5
# praxis
l = [(0, 0), (7, 0), (7, 3), (4, 3), (4, 5), (0, 5)]; assert per(l) == 24 and area(l) == 29 and 24 - 3 - 2 == 19; has('answer="24"')
assert 14 * 9 // 2 == 63 and 4 * math.isqrt(36) == 24 and 2 * (9 + 4) == 26
assert area([(1, 1), (6, 1), (8, 5), (3, 5)]) == 20 and 7 * 4 == 28
assert 4 * 3 - 2 * 1 == 10 and 2 * (4 + 3) == 14 and (120 - 12) * 3 == 324 and 2 * 22 * 3 == 132 and 120 * 3 == 360
print('boss-14: math ok')
